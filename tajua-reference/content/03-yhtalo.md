---
id: jaska-yhtalo
title: Yhtälön ratkaiseminen
template: theory-continuation-practice
language: fi
---

:::::: {.page .theory}
# Yhtälön ratkaiseminen

![Jaska pyöräilee Linnanmäen lähellä](../assets/jaska-linnanmaki.png){width=72%}

Jaska keräsi Suomi–Brasilia-ottelusta 272 tölkkiä. Hänelle jäi bussilippujen jälkeen:

::: {.formula label="Nettotulot" unit="€"}
$$0{,}15\cdot272-2{,}80=38$$
:::

Jaska haluaa ostaa Linnanmäen rannekkeen, joka tässä esimerkissä maksaa 53 €. Montako tölkkiä hänen on kerättävä seuraavassa tapahtumassa saadakseen puuttuvat rahat?

Jaskan isä on korjannut pyörän renkaan. Seuraavalla kerralla bussikuluja ei tule, joten tienestit ovat $0{,}15\cdot x$ euroa.

Jaskalta puuttuu $53-38=15$ euroa. Nyt haluamme tietää, millä luvulla $x$ lausekkeen arvo on 15.

::: {.formula label="Muodostetaan yhtälö"}
$$0{,}15\cdot x=15$$
:::

::: {.definition title="Yhtälö"}
Yhtälö ilmaisee, että kaksi lauseketta ovat yhtä suuret. Yhtälön ratkaiseminen tarkoittaa kaikkien sellaisten tuntemattoman arvojen etsimistä, joilla yhtälö on tosi.
:::
::::::

:::::: {.page .practice}
:::: {.continuation}
## Ratkaistaan yhtälö

Yhtälön molemmat puolet jaetaan samalla nollasta poikkeavalla luvulla.

::: {.example title="Kuinka monta tölkkiä?"}
$$\begin{aligned}
0{,}15x&=15 &&\mid\,/0{,}15\\
x&=15/0{,}15\\
x&=100
\end{aligned}$$

[check: $0{,}15\cdot100=15$. Jaska tarvitsee 100 tölkkiä.]
:::

Pystyviiva kertoo, mikä laskutoimitus tehdään yhtälön molemmille puolille. Tässä jaetaan luvulla 0,15.

Saman voi päätellä sanallisesti. Jaa puuttuva rahamäärä yhden tölkin pantilla:

$$\frac{15\ \text{€}}{0{,}15\ \text{€/tölkki}}=100\ \text{tölkkiä}$$

::: {.note}
Jos jakaminen yhtä pienemmällä luvulla tuntuu hankalalta, seuraavassa luvussa harjoitellaan yksinkertaisempia yhtälöitä.
:::
::::

# Kokeile itse

:::: {.exercise #yhtalo-1 difficulty="1"}
Yhteen muovikassiin mahtuu 40 tölkkiä. Montako kassia tarvitaan 200 tölkille? Muodosta yhtälö ja ratkaise se.

::: {.solution}
$40x=200$, joten $x=5$.
:::
::::

:::: {.exercise #yhtalo-2 difficulty="2"}
Miksi myös yhtälö $0{,}15x+38=53$ kuvaa Jaskan ongelmaa? Mitä kukin luku tarkoittaa?

::: {.solution}
$0{,}15x$ on uusi panttiraha, 38 € on jo kerätty ja 53 € tavoite. Vähentämällä molemmilta puolilta 38 saadaan alkuperäinen yhtälö.
:::
::::
::::::
