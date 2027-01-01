---
id: jaska-vakiotermi
title: Muuttuja ja vakiotermi
template: theory-practice
language: fi
---

:::::: {.page .theory}
# Muuttuja ja vakiotermi

**Jaska saa rahaa pulloista, mutta hänellä voi olla myös kuluja.**

![Jaska huomaa polkupyörän tyhjän renkaan](../assets/jaska-bike-storage.png){width=70%}

Jaska asuu Maunulassa, 6 kilometrin päässä Olympiastadionista. Hän oli lähdössä keräämään pulloja, mutta huomasi pyöränsä eturenkaan olevan tyhjä. Niinpä hän kulkee bussilla.

Oletetaan, että yksi bussilippu maksaa 1,40 €. Jaska tarvitsee meno- ja paluumatkalle omat liput. Kulut ovat yhteensä $2\cdot 1{,}40=2{,}80$ euroa.

Jos Jaska kerää $x$ tölkkiä, hänen nettotulonsa ovat:

::: {.formula label="Jaska tienaa" unit="€"}
$$0{,}15\cdot x-2{,}80$$
:::

::: {.example title="Paljonko jää käteen?"}
- $x=100$: $15-2{,}80=12{,}20$ €
- $x=200$: $30-2{,}80=27{,}20$ €
- $x=300$: $45-2{,}80=42{,}20$ €

[check: Jokaisesta ylimääräisestä tölkistä saa edelleen 0,15 €. Bussikulut eivät muutu.]
:::

::: {.definition title="Vakiotermi"}
Lausekkeessa $0{,}15x-2{,}80$ termi $-2{,}80$ on vakiotermi. Sen arvo ei riipu muuttujan $x$ arvosta.
:::

::: {.note title="Pohdi"}
Miten lauseke muuttuisi, jos Jaska maksaisi bussilippujen lisäksi 10 € ottelulipusta?
:::
::::::

:::::: {.page .practice}
# Kokeile itse

:::: {.exercise #vakiotermi-1 difficulty="1"}
Kuinka paljon Jaskalle jäisi rahaa, jos hän keräisi $x$ pientä muovipulloa, joista saa 0,10 € kappale? Oleta, että bussiliput maksavat yhteensä 2,80 €.

::: {.solution}
$0{,}10x-2{,}80$ euroa.
:::
::::

:::: {.exercise #vakiotermi-2 difficulty="1"}
Jaska kävelee yhden kilometrin 12 minuutissa.

a) Kuinka monta minuuttia kuluu $x$ kilometrin kävelyyn?

b) Kuinka kauan viiden kilometrin kävely kestää? Mikä on Jaskan nopeus kilometreinä tunnissa?

::: {.solution}
a) $12x$ min. b) 60 min eli yksi tunti; nopeus 5 km/h.
:::
::::

:::: {.exercise #vakiotermi-3 difficulty="2"}
### Pyörällä perille

Jaska pyöräilee 20 km/h. Yhteen kilometriin kuluu siis $60/20=3$ minuuttia. Lisäksi pyörän hakemiseen kuluu 2 minuuttia sekä lukitsemiseen ja kävelyyn perillä 3 minuuttia.

![Pyörämatkan vaiheet](../assets/bike-trip-reference.png){width=100%}

a) Muodosta lauseke kokonaisajalle, kun matka on $x$ kilometriä.

b) Laske kokonaisaika kuuden kilometrin matkalle.

c) Ottelu alkaa klo 18.00. Milloin Jaskan on lähdettävä, jotta hän on paikalla 10 minuuttia ennen ottelua?

::: {.solution}
a) $2+3x+3=3x+5$ min. b) 23 min. c) klo 17.27.
:::
::::
::::::
