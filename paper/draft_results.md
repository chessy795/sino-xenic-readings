## 3. Results

All numbers below are from `RESULTS.md`, the supplement, and tables cited as S1–S12 are there. Unless stated otherwise, they refer to the main panel of 18 Zihui dialects and 2,214 characters, with whole-syllable accuracy on held-out phonetic families.

### 3.1 One dialect as a key

Figure 1 and Table S1 give the full ranking. Three dialects lead for every target, namely Guangzhou (Yue), Xiamen (literary Southern Min) and Meixian (Hakka), except for Go-on, where the Wu dialect of Suzhou is second. Guangzhou is first for Sino-Korean, Go-on and Sino-Vietnamese, and Xiamen for Kan-on.

![Figure 1. Whole-syllable accuracy (%) of each Zihui dialect and of the Middle Chinese label as a key to each target (lookup rules, held-out phonetic families). Colour shows a dialect's position within its target column, so colours should not be compared across columns, and the printed numbers are the accuracies.](fig1_heatmap.png)

The leaders cannot be told apart, since for every target the 95% interval for first minus second includes zero (Table 1).

*Table 1. First and second dialect per target (lookup, main panel).*


| target | first | second | first − second (95% CI) |
|---|---|---|---|
| Sino-Korean | Guangzhou 46.7% | Xiamen 44.3% | −0.4 to 5.4 |
| Go-on | Guangzhou 39.6% | Suzhou 39.4% | −2.8 to 3.3 |
| Kan-on | Xiamen 61.6% | Guangzhou 60.7% | −2.2 to 3.8 |
| Sino-Vietnamese | Guangzhou 37.9% | Xiamen 36.1% | −0.9 to 4.5 |

The leaders are far ahead of Beijing (Table 2 and Table S4).

*Table 2. Best dialect minus Beijing (points).*


| target | best − Beijing | 95% CI |
|---|---|---|
| Sino-Korean | +10.1 points | 6.7 to 13.2 |
| Go-on | +5.5 | 2.7 to 8.5 |
| Kan-on | +10.4 | 6.9 to 14.0 |
| Sino-Vietnamese | +4.5 | 1.4 to 7.5 |

All four sign tests give p < .001. Beijing ranks fifth, seventh, fourth and fifth for the four targets, and the baseline (the most common target syllable) scores 1–4%. The bottom of the table is stable, with Wenzhou, Shuangfeng and Hankou the three weakest keys for every target except Go-on.

**Three measures.** Logistic regression ranks Guangzhou first for all four targets. The chance-corrected information measure puts Guangzhou first for Sino-Korean and Sino-Vietnamese, Suzhou for Go-on and Xiamen for Kan-on. Across the 18 dialects the three measures agree well, with Spearman ρ of 0.78–0.93, except logistic regression against the information measure for Go-on (0.68).

**Random splits flatter.** A random character split, which lets the model see other members of a phonetic series, raises every score, so the family holdout matters for the level of the scores.

**Where the lead comes from.** For Sino-Korean, the leaders and Beijing guess the onset about equally well (75–76%). The difference is in the rime, where Guangzhou reaches 57.2% and Beijing 43.4%.

The coda classes show why (Table 3 and Figure 2).

*Table 3. Sino-Korean accuracy by Middle Chinese coda class.*


| Sino-Korean, by Middle Chinese coda | characters | Beijing | Guangzhou |
|---|---|---|---|
| stop coda (entering tone) | 343 | 5.2% | 35.3% |
| labial nasal *-m* | 110 | 3.6% | 47.3% |
| all other | 1,761 | 44.7% | 48.9% |

![Figure 2. Whole-syllable accuracy by Middle Chinese coda class, for Beijing, Guangzhou, Xiamen and the Middle Chinese label (lookup, main panel).](fig2_coda.png)

On the other characters the gap almost vanishes. For Sino-Vietnamese, Beijing is ahead of Guangzhou on the other characters (40.5% against 36.6%), so the whole lead comes from the stop- and *-m*-final syllables.

The Sino-Vietnamese tone category is guessed from Guangzhou's tone 88.8% of the time, and from Beijing's 73.0%.

**Historical kana.** Scored against historical kana spelling, which keeps distinctions that modern kana merges, the lead over Beijing grows. Guangzhou is 10.4 points ahead for Go-on and 14.3 for Kan-on (both p < .001), with Xiamen close behind.

### 3.2 The Middle Chinese label is a better key than any dialect

The *Qieyun* class label beats every dialect for every target, by both predictors (Table 4).

*Table 4. The Middle Chinese label against the best dialect.*


| target | label, lookup | label, logistic | best dialect, logistic |
|---|---|---|---|
| Sino-Korean | 56.1% | 66.5% | 49.8% (Guangzhou) |
| Go-on | 58.7% | 77.3% | 53.5% (Guangzhou) |
| Kan-on | 71.6% | 89.8% | 61.2% (Guangzhou) |
| Sino-Vietnamese | 65.9% | 75.4% | 42.4% (Guangzhou) |

The label carries exactly the contrasts the *Qieyun* tradition records and nothing a modern dialect added later. Most of what makes a dialect a good key is how much of those contrasts it still has.

Adding a dialect to the label helps only a little. After calibration against a shuffled copy (§2.8), a dialect raises held-out accuracy by 1.5–2.9 points for Sino-Korean, and by −0.1 to 2.7 points for the other targets (Table S6). Guangzhou adds about as much as Beijing (2.1 against 1.9 points for Sino-Korean), so Guangzhou's lead as a key on its own lies in the *Qieyun* contrasts it keeps and carries no extra signal. Literary Xiamen is the exception. It is second for Sino-Korean in the main panel (+2.9), and in the wide panel it adds the most of all 39 varieties for Sino-Korean, Go-on and Sino-Vietnamese (+5.2, +3.9 and +2.4). This fits its role as the best partner in a pair (§3.3), since its literary layer seems to carry distinctions that the label does not encode.

**Retention.** Our summary retention score does not by itself track accuracy. Its correlation with lookup accuracy across dialects is 0.01 for Sino-Korean, 0.58 for Go-on, −0.06 for Kan-on and 0.14 for Sino-Vietnamese (Figure 2). Guangzhou and Beijing have nearly the same score (0.453 and 0.448).

The score weighs every Middle Chinese contrast equally, but the Sino-Xenic readings depend on particular ones, above all the codas (§3.1). Beijing keeps the initial and tone classes well but has lost the stop and *-m* codas, so its overall retention looks high while its accuracy on those rimes collapses. What matters is which contrasts a dialect keeps, more than how many. (The retention scatter is Figure S1 in the supplement.)

### 3.3 Two dialects together

Pairs help a great deal (Table 5 and Table S5). By lookup, the best pair gains 11 to 21 points over its better member.

*Table 5. Best pairs of dialects (main panel).*


| target | best pair, lookup | lookup | best pair, logistic | logistic |
|---|---|---|---|---|
| Sino-Korean | Suzhou + Xiamen (tied with Guangzhou + Xiamen) | 55.2% | Guangzhou + Xiamen | 58.3% |
| Go-on | Suzhou + Xiamen | 55.6% | Guangzhou + Xiamen | 63.8% |
| Kan-on | Guangzhou + Xiamen | 73.2% | Guangzhou + Xiamen | 76.4% |
| Sino-Vietnamese | Jinan + Xiamen | 57.0% | Beijing + Xiamen | 59.0% |

All pairs were scored by lookup. The 14 pairs that were among the five best by lookup for any target were also scored by logistic regression, so the logistic column is the best among those 14.

Xiamen is in the best pair for every target. Its literary layer, which we used throughout, keeps the codas and complements dialects that are weak there.

Beijing pairs well too, since Beijing + Xiamen reaches 54.4% for Sino-Korean and 56.4% for Sino-Vietnamese, within one or two points of the best pair.

Pairs still fall short of the label. In the same logistic model, the best pairs are 8–16 points below the label alone, at 58.3 against 66.5 for Sino-Korean, 63.8 against 77.3 for Go-on, 76.4 against 89.8 for Kan-on and 59.0 against 75.4 for Sino-Vietnamese. Lookup rules under-fit the label's fine classes, so a lookup comparison would flatter the pairs, and we do not use it.

### 3.4 Go-on and Kan-on

Raw accuracy shows a clear Wu pattern. Suzhou ranks second for Go-on but fifteenth for Kan-on, Shanghai ranks fifth for Go-on and fourteenth for Kan-on, and Wenzhou, last for the other three targets, ranks eleventh for Go-on.

No other group moves this way. Go-on is generally traced to the Chinese of the lower Yangzi in the fifth and sixth centuries (Miyake 2003), so this is the pattern a Jiangnan donor would leave.

Once the Middle Chinese label is in the model, the pattern is no longer detectable within about 1–2 points. After calibration, the Go-on-minus-Kan-on differences are about one point either way. They are also unstable, since Suzhou is +1.6 in the main panel but −0.6 in the wide panel, where the scores rest on a different set of characters (Figure 3). In the wide panel the five Wu varieties average +0.3, against +0.2 for Min, and no group stands apart.

![Figure 3. Go-on minus Kan-on, calibrated gain over the Middle Chinese label (wide panel). Differences under about 1.5 points are within run-to-run noise.](fig3_go_kan.png)

On this evidence, the Wu lean towards Go-on most likely reflects contrasts that both kept from Middle Chinese and that Kan-on and most other dialects merged. We see no sign of a post-*Qieyun* development shared with the Go-on donor.

### 3.5 Beyond the Zihui: 39 varieties

The wide panel adds one published table for each *Language Atlas* subgroup that the Zihui lacks, bringing it to 39 varieties scored on 1,560 characters (Table S11 and Figure 4).

**Cantonese and Xiamen are joined at the top by Guangxi Yue and Pinghua.** The seven highest mean ranks go to Guangzhou, Xiamen and five Yue and Pinghua varieties. Guangzhou is first for Sino-Korean and Go-on, and Xiamen for Kan-on. For Sino-Vietnamese three Guangxi varieties lead, which are Nanning Laokou (Pinghua, 45.4%), Pingnan Daxin (Yong-Xun Yue, 45.3%) and Mengshan Chentang (Goulou Yue, 45.2%). Next come Yangjiang (Gao-Yang Yue, 39.8%), then Guangzhou and Xiamen (both 38.8%), with Beijing at 34.8%.

![Figure 4. Whole-syllable accuracy (%) in the wide panel (39 varieties, 1,560 characters). Colour as in Figure 1. † marks the 21 MCPDict tables. Ranks below the leading group mix data sources and should not be read closely.](fig4_wide_heatmap.png)

As in the main panel, the leaders cannot be separated from each other, since every first-minus-second interval includes zero. All are well ahead of Beijing, by 4.8 to 10.6 points depending on the target.

**The Sino-Vietnamese result fits the geography.** Guangxi borders northern Vietnam, and Yue has long been compared with Sino-Vietnamese (Hashimoto 1978). The Guangxi lead is again concentrated in the stop-final syllables, where Pingnan Daxin gets 49% of entering-tone characters right, against 38% for Guangzhou and 5% for Beijing.

Each of the three leads Guangzhou by 6.4–6.7 points (95% intervals from about 3.5 to 9.5, with sign tests p < .001). That gap is only a little larger than the largest effect of data source alone in the same-city check for Sino-Vietnamese (5.1 points, §3.7). The Guangxi tables come from different studies than the Guangzhou one, so part of the gap could be a source effect.

**Southern is not enough.** Jiao-Liao Mandarin (Anqiu Linghe) ranks above Beijing for every target. The Min varieties added from outside the Zihui (Leizhou, Wenchang, Xianyou, Jian'ou, Shaxian) rank near the bottom, with Hui and Wenzhou. On characters with a Middle Chinese stop coda, these Min varieties get 6–24% of target syllables right, where Guangzhou gets 29–49% and literary Xiamen 26–34%. Part of this is real coda change in these Min varieties, which have reduced or reshaped the stop codas that the Sino-Xenic readings kept. Part may come from the tables themselves, since MCPDict tables often leave literary and colloquial readings unmarked, and our fallback then takes the first listed reading. These ranks mix phonology with the table's marking practice.

**Pairs.** In the wide panel, the best pairs again join a Mandarin or Wu variety with a southern one. They are Harbin + Nanning Laokou for Sino-Korean (57.4%), Suzhou + Mengshan Chentang for Go-on (55.1%), Xiamen + Nanning Laokou for Kan-on (73.8%) and Jinan + Nanning Laokou for Sino-Vietnamese (60.0%).

**Agreement and gains.** Lookup and logistic regression agree across the 39 varieties (Spearman ρ 0.87–0.96). After calibration, adding a variety to the label raises accuracy by 0–5 points, typically 1–3. For Sino-Vietnamese, the Guangxi varieties add no more than others (0.5–1.5 points, against 0.8 for both Guangzhou and Beijing).

The source caveat of §3.7 applies to all 21 added tables. Each comes from a different published study, so their exact ranks below the leading group should not be read closely.

### 3.6 Comparison with Eom (2005)

Eom (2005) ranked eleven Zihui dialects against Sino-Korean by phonological similarity. His values reach us only through a secondary summary (Table S12) and are still to be checked against his own table 24.

On those values, his order and ours agree well, with Spearman ρ = 0.82 (p = .002) against our accuracy and 0.85 (p = .001) against our information measure. Both studies put Wenzhou and Shuangfeng at the bottom, and they differ at the top. Eom's top three are Meixian, Xiamen and Chaozhou, with Guangzhou fifth, while ours are Guangzhou, Xiamen and Meixian, with Chaozhou sixth.

### 3.7 Robustness

**Characters with several readings.** Re-scoring each dialect only on the characters it reads one way leaves the ranking unchanged, with ρ ≥ 0.97 for every target (Table S9). Xiamen has the most characters with more than one segmental reading (32%), and its accuracies drop by 0.5–1.2 points.

**Source of the data.** Sixteen Zihui cities also have an MCPDict table from a later, independent source. Scored on the same 1,458 characters (Table S10), the two sources differ by 0.5–1.4 points on average, and the top two (Guangzhou, Meixian) are the same in both. Below that, the order is not stable. Shanghai and Yangzhou lose up to 7 points in the later sources, as much as the whole spread from rank four to rank sixteen, and for Sino-Korean the rank correlation between the two sources is only 0.69.

The top of each ranking holds across data sources, but the order in the middle should not be read closely. Xiamen has no second table in the check. The same caveat applies to every MCPDict variety in §3.5.

**Fold assignment.** The scores depend slightly on how phonetic families are dealt into folds. Of the 748 family groups in the main panel, 312 are single characters. We repeated the lookup scores under five different fold assignments (seeds 1–5, in `work/seeds_*.json`), and a single accuracy moves by at most 3 points across them.

In the main panel, Guangzhou is first in all five runs for Sino-Korean, Go-on and Sino-Vietnamese. For Kan-on, Xiamen is first in three runs and Guangzhou in two, and averaged over the five, Guangzhou and Xiamen are 60.8% and 60.7% for Kan-on.

In the wide panel, Guangzhou is first in all five runs for Sino-Korean and Go-on, and Nanning Laokou is first for Kan-on in four runs. For Sino-Vietnamese, the three Guangxi varieties share first place. The leading group is stable, while the order inside it is not.
