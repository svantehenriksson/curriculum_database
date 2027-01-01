from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pypandoc
import yaml
from lxml import html as lx


def _pandoc_executable() -> str:
    return pypandoc.get_pandoc_path()


def run(args: list[str], source: str | None = None) -> str:
    if args and args[0] == "pandoc":
        args = [_pandoc_executable(), *args[1:]]
    return subprocess.run(
        args,
        input=source,
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
    ).stdout


def preprocess_markdown(source: str) -> str:
    # Author-friendly markers as whole-line directives.
    return re.sub(r"^\[(caption|check): (.+)\]$", r"::: {.\1}\n\2\n:::", source, flags=re.M)


def walk(node: Any):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from walk(value)


def remove_solutions(node: Any) -> Any:
    if isinstance(node, list):
        kept = []
        for item in node:
            if isinstance(item, dict) and item.get("t") == "Div":
                classes = item.get("c", [[], []])[0][1]
                if "solution" in classes:
                    continue
            kept.append(remove_solutions(item))
        return kept
    if isinstance(node, dict):
        return {k: remove_solutions(v) for k, v in node.items()}
    return node


def ast_to_html_fragment(ast_obj: dict[str, Any]) -> str:
    return run(["pandoc", "-f", "json", "-t", "html5", "--mathml", "--wrap=none"], json.dumps(ast_obj, ensure_ascii=False))


@dataclass
class RenderedSpread:
    spread_id: str
    spread_html: str
    left_page_html: str
    right_page_html: str
    solution_html: str
    page_left_no: int
    page_right_no: int


def _tag(cls: str, text: str) -> lx.HtmlElement:
    elem = lx.Element("div", {"class": cls})
    elem.text = text
    return elem


def _decorate_page(page: lx.HtmlElement, page_no: int) -> None:
    page.set("id", f"page-{page_no}")
    page.append(_tag("folio", str(page_no)))


def _decorate_components(page: lx.HtmlElement) -> None:
    for elem in page.iter("div"):
        classes = elem.get("class", "").split()
        if "formula" in classes:
            label = elem.attrib.pop("data-label", elem.attrib.pop("label", ""))
            unit = elem.attrib.pop("data-unit", elem.attrib.pop("unit", ""))
            expr = lx.Element("div", {"class": "formula-expression"})
            for child in list(elem):
                expr.append(child)
            elem.append(_tag("formula-label", label))
            elem.append(expr)
            elem.append(_tag("formula-unit", unit))
        elif any(x in classes for x in ("example", "definition", "note")):
            title = elem.attrib.pop("data-title", elem.attrib.pop("title", ""))
            if title:
                elem.insert(0, _tag("box-title", title))


def _rewrite_image_paths(root: lx.HtmlElement, markdown_path: Path, output_dir: Path) -> None:
    for img in root.iter("img"):
        src = img.get("src")
        if not src:
            continue
        # Keep absolute URLs untouched.
        if re.match(r"^[a-zA-Z]+://", src):
            continue
        source_abs = (markdown_path.parent / src).resolve()
        relative_from_output = Path(os.path.relpath(source_abs, output_dir.resolve())).as_posix()
        img.set("src", relative_from_output)


def _validate_pages(root: lx.HtmlElement, spread_id: str) -> tuple[lx.HtmlElement, lx.HtmlElement]:
    pages = list(root)
    if len(pages) != 2:
        raise ValueError(f"{spread_id}: expected exactly 2 top-level pages, got {len(pages)}")
    if "page" not in pages[0].get("class", "").split() or "theory" not in pages[0].get("class", "").split():
        raise ValueError(f"{spread_id}: first page must be .page.theory")
    if "page" not in pages[1].get("class", "").split() or "practice" not in pages[1].get("class", "").split():
        raise ValueError(f"{spread_id}: second page must be .page.practice")
    return pages[0], pages[1]


def _validate_exercises(spread_id: str, ast_obj: dict[str, Any], seen_ids: set[str]) -> str:
    exercises = [n for n in walk(ast_obj.get("blocks", [])) if n.get("t") == "Div" and "exercise" in n["c"][0][1]]
    ids = [n["c"][0][0] for n in exercises]
    if not ids or any(not x for x in ids):
        raise ValueError(f"{spread_id}: exercise IDs missing")
    dup = set(ids).intersection(seen_ids)
    if dup:
        raise ValueError(f"{spread_id}: duplicate exercise IDs across book: {sorted(dup)}")
    seen_ids.update(ids)

    parts: list[str] = [f"<h1>{html.escape(spread_id)}</h1>"]
    for i, exercise in enumerate(exercises, 1):
        solution_nodes = [n for n in walk(exercise) if n.get("t") == "Div" and "solution" in n["c"][0][1]]
        if len(solution_nodes) != 1:
            raise ValueError(f"{spread_id}: exercise {ids[i-1]} requires exactly one solution")
        mini = {**ast_obj, "blocks": solution_nodes[0]["c"][1]}
        parts.append(f"<h3>{i}. ({html.escape(ids[i-1])})</h3>")
        parts.append(ast_to_html_fragment(mini))
    return "".join(parts)


def render_spread(
    markdown_path: Path,
    spread_id: str,
    page_left_no: int,
    seen_exercise_ids: set[str],
    output_dir: Path,
) -> RenderedSpread:
    source = preprocess_markdown(markdown_path.read_text(encoding="utf-8"))
    ast_obj = json.loads(
        run(
            [
                "pandoc",
                "-f",
                "markdown+fenced_divs+tex_math_dollars+yaml_metadata_block",
                "-t",
                "json",
            ],
            source,
        )
    )

    solution_html = _validate_exercises(spread_id, ast_obj, seen_exercise_ids)
    student_ast = remove_solutions(ast_obj)
    student_fragment = ast_to_html_fragment(student_ast)

    root = lx.fragment_fromstring(student_fragment, create_parent="div")
    _rewrite_image_paths(root, markdown_path, output_dir)
    left, right = _validate_pages(root, spread_id)
    _decorate_components(left)
    _decorate_components(right)
    _decorate_page(left, page_left_no)
    _decorate_page(right, page_left_no + 1)

    left_html = lx.tostring(left, encoding="unicode", method="html")
    right_html = lx.tostring(right, encoding="unicode", method="html")
    spread_html = f'<section class="spread" data-spread-id="{html.escape(spread_id)}">{left_html}{right_html}</section>'

    return RenderedSpread(
        spread_id=spread_id,
        spread_html=spread_html,
        left_page_html=left_html,
        right_page_html=right_html,
        solution_html=solution_html,
        page_left_no=page_left_no,
        page_right_no=page_left_no + 1,
    )


def css_vars_from_theme(theme: dict[str, Any]) -> str:
    pairs: dict[str, str] = {}
    for section, data in theme.items():
        if not isinstance(data, dict):
            continue
        for key, value in data.items():
            name = key.replace("_", "-")
            if section == "page" and key in ("width", "height"):
                name = f"page-{name}"
            pairs[name] = str(value)
    return ":root{" + "".join(f"--{k}:{v};" for k, v in pairs.items()) + "}"


def make_document(title: str, body: str, css: str, js: str = "") -> str:
    script = f"<script>{js}</script>" if js else ""
    return (
        "<!doctype html><html lang='fi'><head><meta charset='utf-8'>"
        f"<title>{html.escape(title)}</title><style>{css}</style></head>"
        f"<body>{body}{script}</body></html>"
    )


OVERFLOW_JS = r"""
(() => {
  function mmToPx(mm){ return mm * 96 / 25.4; }
  const pages = [...document.querySelectorAll('.page')];
  const report = [];
  for (const page of pages) {
    const style = getComputedStyle(page);
    const bottomPad = parseFloat(style.paddingBottom);
    const topPad = parseFloat(style.paddingTop);
    const innerHeight = page.clientHeight - topPad - bottomPad;
    const children = [...page.children].filter(el => !el.classList.contains('folio'));
    for (const child of children) {
      const top = child.offsetTop - topPad;
      const bottom = top + child.offsetHeight;
      if (bottom > innerHeight + 1) {
        report.push({
          pageId: page.id,
          spreadId: page.closest('.spread')?.dataset.spreadId || null,
          className: child.className,
          overflowPx: +(bottom - innerHeight).toFixed(2),
          overflowMm: +((bottom - innerHeight) * 25.4 / 96).toFixed(2)
        });
      }
    }
  }
  window.__TAJUA_OVERFLOW__ = report;
  const pre = document.createElement('pre');
  pre.id = 'overflow-report';
  pre.style.display = 'none';
  pre.textContent = JSON.stringify(report, null, 2);
  document.body.appendChild(pre);
})();
"""


def load_manifest(manifest_path: Path) -> dict[str, Any]:
    manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict) or "spreads" not in manifest or "theme" not in manifest:
        raise ValueError("Manifest must include at least 'spreads' and 'theme'.")
    return manifest


def render_book(manifest_path: Path, output_dir: Path) -> dict[str, Path]:
    root = manifest_path.resolve().parent
    manifest = load_manifest(manifest_path)
    theme = yaml.safe_load((root / manifest["theme"]).read_text(encoding="utf-8"))
    css = css_vars_from_theme(theme) + (Path(__file__).resolve().parents[2] / "templates" / "base.css").read_text(encoding="utf-8")

    page_no = int(manifest.get("start_page", 2))
    seen_exercise_ids: set[str] = set()
    rendered: list[RenderedSpread] = []
    for spread in manifest["spreads"]:
        spread_path = root / spread
        spread_id = spread_path.stem
        rendered.append(render_spread(spread_path, spread_id, page_no, seen_exercise_ids, output_dir))
        page_no += 2

    spread_body = "".join(r.spread_html for r in rendered)
    page_body = "".join(
        f'<section class="single-page" data-spread-id="{html.escape(r.spread_id)}">{r.left_page_html}</section>'
        f'<section class="single-page" data-spread-id="{html.escape(r.spread_id)}">{r.right_page_html}</section>'
        for r in rendered
    )
    solutions_body = "".join(r.solution_html for r in rendered)

    output_dir.mkdir(parents=True, exist_ok=True)
    spread_html = output_dir / "preview-spreads-a3.html"
    page_html = output_dir / "preview-pages-a4.html"
    solutions_html = output_dir / "solutions.html"
    overflow_json = output_dir / "overflow-report.json"

    spread_css = css + "\n@page{size:420mm 297mm;margin:0;}"
    page_css = css + "\n@page{size:210mm 297mm;margin:0;}"

    spread_html.write_text(make_document(manifest.get("title", "TAJUA spreads"), spread_body, spread_css, OVERFLOW_JS), encoding="utf-8")
    page_html.write_text(make_document(manifest.get("title", "TAJUA pages"), page_body, page_css, OVERFLOW_JS), encoding="utf-8")
    solutions_html.write_text(
        make_document(
            "TAJUA solutions",
            solutions_body,
            css_vars_from_theme(theme)
            + "body{font-family:var(--body-family);max-width:180mm;margin:15mm auto;color:var(--ink)}h1{color:var(--burgundy)}",
        ),
        encoding="utf-8",
    )
    overflow_json.write_text("[]", encoding="utf-8")

    return {
        "spreads_html": spread_html,
        "pages_html": page_html,
        "solutions_html": solutions_html,
        "overflow_report": overflow_json,
    }


def _chrome_export(html_path: Path, pdf_path: Path) -> None:
    chrome = shutil.which("chromium") or shutil.which("google-chrome") or shutil.which("chrome")
    if not chrome:
        raise RuntimeError("No Chromium/Chrome found in PATH for PDF export.")
    subprocess.run(
        [
            chrome,
            "--headless",
            "--disable-gpu",
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            html_path.as_uri(),
        ],
        check=True,
    )


def export_pdf(html_path: Path, pdf_path: Path) -> None:
    _chrome_export(html_path.resolve(), pdf_path.resolve())


def main() -> None:
    parser = argparse.ArgumentParser(description="TAJUA publishing engine")
    parser.add_argument("--manifest", required=True, help="Path to manifest.yaml")
    parser.add_argument("--out", required=True, help="Output directory")
    parser.add_argument("--pdf", action="store_true", help="Also export A4 and A3 PDFs")
    args = parser.parse_args()

    out_paths = render_book(Path(args.manifest), Path(args.out))
    if args.pdf:
        export_pdf(out_paths["pages_html"], Path(args.out) / "pages-a4.pdf")
        export_pdf(out_paths["spreads_html"], Path(args.out) / "spreads-a3.pdf")
    print(json.dumps({k: str(v) for k, v in out_paths.items()}, indent=2))


if __name__ == "__main__":
    main()
