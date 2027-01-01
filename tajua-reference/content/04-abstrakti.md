---
id: jaska-abstrakti
title: Yhtälön abstrakti ratkaisu
template: theory-continuation-practice
language: fi
---

:::::: {.page .theory}
# Yhtälön abstrakti ratkaisu

Yhtälön ratkaiseminen on hyödyllistä myös silloin, kun emme vielä tiedä, mitä tuntematon $x$ tarkoittaa. Tarkastellaan samaa yhtälöä eri tilanteissa:

$$5\cdot x=20$$

Montako viiden euron seteliä vastaa yhtä 20 euron seteliä?

![Viiden euron setelit ja 20 euroa](../assets/equation-money.png){width=67%}

Montako 5 kg:n painoa vastaa 20 kg:aa?

![Vaaka ja painot](../assets/equation-weights.png){width=38%}

Mikä luku tulee kertoa viidellä, jotta saadaan 20?

![Viisi yhtä suurta tuntematonta lukua](../assets/equation-boxes.png){width=67%}

**Sama yhtälö voi kuvata monia eri tilanteita.**

::: {.example title="Ratkaistaan yhtälö"}
$$\begin{aligned}
5x&=20 &&\mid\,/5\\
x&=4
\end{aligned}$$

[check: $5\cdot4=20$.]
:::

Kun kaksi lukua ovat yhtä suuret, ne ovat yhtä suuret myös jaettaessa molemmat samalla nollasta poikkeavalla luvulla. Näin $x$ jäi yksin vasemmalle puolelle.
::::::

:::::: {.page .practice}
:::: {.continuation}
## Hieman edistyneempi yhtälö

$$5x-4=16$$

Se voi tarkoittaa esimerkiksi: montako viiden euron kirjaa Jaskan täytyy myydä kirpputorilla, jotta neljän euron pöytämaksun jälkeen jää 16 euroa?

::: {.example title="Ratkaisu"}
$$\begin{aligned}
5x-4&=16 &&\mid\,+4\\
5x&=20 &&\mid\,/5\\
x&=4
\end{aligned}$$

[check: $5\cdot4-4=16$.]
:::

Ensin lisätään molemmille puolille 4. Sitten jaetaan molemmat puolet viidellä.
::::

# Kokeile itse

:::: {.exercise #abstrakti-1 difficulty="1"}
Ratkaise $x$.

a) $2x=10$

b) $x-2=3$

c) $8x=16$

::: {.solution}
a) 5, b) 5, c) 2.
:::
::::

:::: {.exercise #abstrakti-2 difficulty="2"}
Ratkaise $x$.

a) $2x+1=5$

b) $5x-3=7$

c) $0{,}5x+3=4$

::: {.solution}
a) 2, b) 2, c) 2.
:::
::::

:::: {.exercise #abstrakti-3 difficulty="3"}
Miksi esimerkissä $5x-4=16$ on kätevää lisätä ensin 4 sen sijaan, että aloittaisi jakamalla viidellä? Voiko myös jakamalla päästä oikeaan tulokseen?

::: {.solution}
Lisäämällä 4 saadaan heti $5x=20$. Jakaminen ensin on myös sallittu, mutta tuottaa $x-4/5=16/5$ ja ylimääräistä murtolukujen käsittelyä.
:::
::::

::: {.note title="Muista"}
Yhtälön ratkaisujoukko säilyy, kun molemmille puolille lisätään tai niiltä vähennetään sama luku tai molemmat kerrotaan tai jaetaan samalla nollasta poikkeavalla luvulla.
:::
::::::
