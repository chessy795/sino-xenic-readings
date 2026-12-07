# Is Cantonese the best key to Sino-Korean, Sino-Japanese and Sino-Vietnamese readings? A held-out test of 39 Chinese varieties

Peter Pang · Independent Researcher, Hong Kong · ORCID [0009-0006-5503-0604](https://orcid.org/0009-0006-5503-0604)

Correspondence: via the ORCID profile above · Preprint v1.1, December 2026 · not peer reviewed

## Abstract

A learner who already reads Chinese characters in one Chinese variety has a head start on the Chinese-derived readings of Korean, Japanese and Vietnamese, and learners often say that a southern variety gives a bigger head start than Mandarin. We measure that head start by testing 39 modern Chinese varieties as keys to Sino-Korean, Go-on, Kan-on and Sino-Vietnamese readings, taking the 18 dialects of the *Hanyu Fangyin Zihui* plus one published table for each further *Language Atlas of China* subgroup. Each variety is scored alone and in pairs, on characters from phonetic families unseen in training, with lookup rules that a learner can read, logistic regression and a chance-corrected information measure. Cantonese (Guangzhou) and literary Southern Min (Xiamen) share the lead for every target, with Hakka (Meixian) close behind, and Guangxi Yue and Pinghua match them and lead for Sino-Vietnamese. The leaders beat Beijing Mandarin by about 5–10 points of whole-syllable accuracy, almost entirely on syllables with a Middle Chinese stop or *-m* coda. Knowing a second variety helps more than choosing the right first one, since pairs gain 11–21 points over their better member, and literary Southern Min is in the best pair for every target. The *Qieyun* class label beats every variety, and a variety typically adds only 1–3 points to it. The Wu lean towards Go-on is not detectable once the label is included. The head start mainly reflects Middle Chinese contrasts that the variety and the borrowed readings both kept, and donor features that the *Qieyun* categories already record are beyond this test. We release scores, rules and code.

## 1. Introduction

A speaker of Cantonese who starts Korean soon notices that 學 is *hak* in Korean and *hok6* at home, while a speaker of Mandarin has to connect *hak* with *xué*. The same character is *gaku* in Japanese and *học* in Vietnamese, and all of these readings go back to one Middle Chinese syllable with a stop coda (匣 + 覺), which Cantonese kept and Mandarin lost. Readers of Chinese characters bring their own pronunciations to Korean, Japanese and Vietnamese, and learners and teachers often say that a southern variety is a better guide than Mandarin. Philologists have long known which Chinese varieties keep the contrasts the borrowed readings kept. This paper asks how large the southern head start is, for which language, and from which variety, when it is measured on characters the measure has not seen.

We put numbers on that head start by scoring how well each modern Chinese variety, alone and in pairs, predicts Sino-Korean, Go-on, Kan-on and Sino-Vietnamese readings. We cover the eighteen dialects of the *Hanyu Fangyin Zihui* in depth, then 39 varieties with one for each *Language Atlas* subgroup that has a published table, and the test characters come from phonetic families never seen in training. The scoring uses lookup rules that a learner can read, logistic regression as a second model, and a chance-corrected information measure. A comparison with Middle Chinese class labels then separates two reasons a variety can predict well, which are keeping Middle Chinese contrasts and sharing later developments with a donor variety.

That question breaks into three parts.

1. Which variety is the best single key to each target, and how far ahead of Mandarin is it?
2. How much does a second variety add?
3. Does the head start come from old contrasts that both sides kept, or from a closer tie between a variety and the donor of the borrowing?

In brief, Cantonese and literary Southern Min share the lead for all four targets, 5–10 points ahead of Mandarin, and Guangxi Yue and Pinghua join them in a wider panel. Literary Southern Min is the best partner in a pair. The *Qieyun* categories themselves are a better key than any dialect, and dialects add little to them.

### 1.1 What is already known

**Rankings against Sino-Korean exist.** Eom (2005) compared eleven dialects from the *Hanyu Fangyin Zihui* with Sino-Korean using Cheng's correspondence measures (Cheng 1997), and the winner depended on the measure. On phonological similarity Meixian Hakka came first, ahead of Xiamen and Chaozhou Min, and on two-way communication degree it was Guangzhou. Cheng's DOC database (Cheng 1997) put the eighteen Zihui dialects beside Sino-Korean, Go-on and Kan-on readings and measured correspondence between them. Eom (2024) and Qian (2018) date the core of Sino-Korean to Tang Chang'an, and they explain the modern similarities as shared retention of Middle Chinese contrasts, with no appeal to southern ancestry.

**Pairwise predictability has been measured for Mandarin.** Luo, Yang and Sun (2018) and Luo, Yang, Sun and Chen (2019) measured how consistently Sino-Korean syllables correspond to Mandarin ones, at the syllable and sub-syllable levels, as a learning aid. Nguyen, Ngo and Chen (2018) predicted Cantonese readings from Mandarin, Korean and Vietnamese readings with neural models on Unihan. Our own earlier preprint (Pang 2026) compared five languages and found Cantonese about ten points ahead of Mandarin as a guide to Korean and Japanese, with the advantage concentrated in stop- and *-m*-final syllables.

**Qualitative work links southern varieties to particular strata.** Go-on has been tied to southern Chinese of the fifth and sixth centuries (Miyake 2003). Sino-Vietnamese has been compared with Yue and Min (Hashimoto 1978), and its strata have been dated (Alves 2018; Phan 2025). Pedagogical work has set Cantonese codas beside Sino-Korean ones (Im and Kim 2020), and naming studies show that Cantonese learners of Korean are faster on phonologically similar Sino-Korean words (Lee-Kim, Ren and Mok 2021).

**Information measures of correspondence predictability are established.** Moberg, Gooskens, Nerbonne and Vaillette (2007) used conditional entropy to measure asymmetric intelligibility between related languages. Lai (2024) used implicative entropy to evaluate reconstructions and subgrouping. Luo and Sun (2025) used adjusted mutual information across twenty Chinese dialects in reconstructing Middle Chinese initials. Computational reconstruction and reflex prediction on Sinitic data are active fields (Chang, Cui, Kim and Mortensen 2022; List et al. 2022; Liu, Shi, Zhou and Zhang 2026), and their targets are Middle Chinese or modern varieties, which leaves the Sino-Xenic layers open.

### 1.2 What this paper adds

The idea is old, and what we add is the measurement. To our knowledge, this is the first study to compare 39 modern Chinese varieties (18 from one source in depth, plus one for each further *Language Atlas* subgroup with a published table), singly and in pairs, as out-of-sample predictive keys to all three Sino-Xenic reading systems, namely Sino-Korean, Sino-Japanese with Go-on and Kan-on separated, and Sino-Vietnamese. It uses interpretable lookup rules, a statistical model and a chance-corrected information measure under phonetic-family holdout validation, and separates Middle Chinese retention from signal beyond the *Qieyun* categories.

The paper does not claim that the best predictor is the donor of any Sino-Xenic layer. High predictability mainly reflects shared retention, as Eom (2005, 2024) and Qian (2018) argue.

## 2. Data and methods

### 2.1 Varieties

**Main panel (18 dialects, one source).** The main panel holds the eighteen dialects of the *Hanyu Fangyin Zihui* (Beijing Daxue 1962/1989), taken from the digital edition of the DOC project (Cheng 1997), as released by Lexibank (beidazihui, CC BY 4.0). They are the Mandarin dialects of Beijing, Jinan, Xi'an, Hankou, Chengdu and Yangzhou, the Jin dialect of Taiyuan, the Wu dialects of Suzhou, Shanghai and Wenzhou, the Xiang dialects of Changsha and Shuangfeng, the Gan dialect of Nanchang, the Hakka dialect of Meixian, the Yue dialect of Guangzhou, and the Min dialects of Xiamen, Chaozhou and Fuzhou.

These include all eleven dialects that Eom (2005) ranked against Sino-Korean. All eighteen come from one source with one transcription practice and marked literary readings, which keeps source effects out of the main comparison.

**Wide panel (39 varieties).** The Zihui has no Hui, Pinghua, Southern Wu, Northern, Central, Puxian, Lei-Qiong or Shao-Jiang Min, no Yue outside Guangfu, no Hakka outside Meixian, and only one Gan dialect. For each subgroup of the *Language Atlas of China* (2nd ed.; Institute of Linguistics et al. 2012) that the Zihui lacks, we added one dialect table from the MCPDict compilation (osfans/MCPDict, release of 7 December 2026). The rule was fixed before scoring. The table must come from a published source, must not be a dialect island, and must cover at least 85% of the base character set (§2.2), and among the tables that qualify we took the one with the highest coverage.

Twenty-one subgroups had such a table. They are Northeastern, Jiao-Liao and Lan-Yin Mandarin, Jinqu and Shangli Wu, Hui, Fu-Guang Gan, Tingzhou and Yuxin Hakka, Siyi, Gao-Yang, Goulou, Yong-Xun and Qin-Lian Yue, Southern Guangxi Pinghua, and Northern, Central, Puxian, Lei, Qiong-Wen and Shao-Jiang Min. Taizhou Wu had none. Appendix A lists the tables and their sources.

**Same-city check.** For sixteen Zihui cities, MCPDict also has a table from a different, later source. Each city is scored from both sources on the same characters (§3.7), so we can see how much the data source alone moves a score.

### 2.2 Targets and characters

The targets are Sino-Korean, Japanese Go-on, Japanese Kan-on and Sino-Vietnamese readings, taken from the 2016 database of the MCPDict app (MaigoAkisame 2016). That database keeps each source's order of readings, with Sino-Korean from the Naver hanja dictionary, Go-on and Kan-on from *Kanjigen* (5th ed.), which labels the two strata separately, and Sino-Vietnamese from a Hán–Việt dictionary excerpt.

We used the first listed reading. Japanese readings are scored in modern kana spelling, romanised, with historical kana spelling as a secondary target. Unihan merges Go-on and Kan-on into one field, so it was not used for Japanese.

Middle Chinese is represented by the Zihui's own label for each character, for example 果開一去箇定. The label is split into an onset, which is the initial (母), a rime, which combines the rhyme group, openness, division and rhyme (攝呼等韻), and a tone, which is the tone class (聲).

These labels are categories and do not amount to a reconstruction (for the categories see Pulleyblank 1984). They carry exactly the contrasts the *Qieyun* tradition records.

Where the Zihui has two entries for one character (another Middle Chinese reading), we kept the first, dropping 123 entries. Simplified-character tables in MCPDict were mapped to traditional characters through Unihan, and only where the mapping is one-to-one.

The base set holds the 2,550 Zihui characters that have a Middle Chinese label and all six target readings. The main panel uses the 2,214 base characters read in all eighteen dialects, the wide panel uses the 1,560 read in all 39 varieties, and the same-city check uses 1,458.

### 2.3 One reading per character

For characters with literary and colloquial readings we used the literary one, because the Sino-Xenic readings were borrowed as literary readings. This matters most for Xiamen, where 757 characters have both. Elsewhere the first listed reading was used.

For the MCPDict tables we took, in order of preference, a reading marked literary (文), then an unmarked reading, then a reading not marked colloquial (白) or as a semantic loan (訓).

Characters with more than one segmental reading in a variety are flagged, and a robustness check re-scores each variety on the characters it reads only one way (§3.7).

### 2.4 Segmentation

Every reading was split into onset, rime and tone, where the rime includes medials and the coda. Tone is the variety's own category label (for the Zihui, the tone value), so it is never compared across varieties. Sino-Korean and Japanese have no tone, and Sino-Vietnamese has six.

We scored onset, rime, whole syllable (onset and rime, no tone) and, for Sino-Vietnamese, tone, each separately. The headline measure is whole-syllable accuracy.

### 2.5 Held-out evaluation

Characters with a shared phonetic component tend to share readings, so a random split lets a model memorise a series and look better than it is.

We linked characters through every Unihan kPhonetic class they belong to (Unicode Consortium 2026), taking the links transitively. Three main-panel characters have no kPhonetic entry and stand alone. In the main panel this gave 748 groups, the largest with 27 characters. Whole groups were assigned to ten folds, so every test character comes from a phonetic family absent from training. A random character split is reported for comparison.

The baseline for each target is its most common syllable in training.

### 2.6 Two predictors

**Lookup rules.** For each target part, the guess is the value most often seen in training with the same source value, needing at least three training characters. Keys back off in three steps, from the full source syllable with tone, to the onset (or rime) with tone, to the onset (or rime) alone.

For the Middle Chinese label, the rime key backs off further, first to rhyme group, openness and division, then to rhyme group and division. If the whole-syllable key is unseen, the guess joins the guessed onset to the guessed rime. Simplified one-part versions of these rules, for reading, are in Appendix B.

**Logistic regression.** Two independent multinomial logistic regressions (C = 10, lbfgs, at most 300 iterations) predict the target onset and the target rime, and a syllable counts as right when both are right. The source features are one-hot. They are the onset, rime and tone and their combinations, and for the Middle Chinese label also its components (rhyme group, openness and division) and their combinations with the initial.

The model was chosen before looking at results and uses the same folds.

**Pairs.** For two varieties, the lookup key joins both varieties' onsets, rimes or whole segmental syllables, and unlike single-variety lookup, pair keys do not use tone. When the joint key has too few training characters, the rule takes the more confident single-variety guess. All pairs were scored by lookup, and the five best pairs per target were rescored by logistic regression.

### 2.7 Chance-corrected information

A source with many distinct syllables carries more information about any target by chance alone. To correct for this we report (I − E) / (H − E), where I is the mutual information between source and target syllables, H is the target entropy, and E is the mean of I over 200 random permutations of the source syllables.

This is Theil's uncertainty coefficient with a permutation correction for chance, in the spirit of adjusted mutual information (Nguyen, Epps and Bailey 2010). It compares segmental syllables only, with source tone left out. It is 0 at chance and 1 when the source fixes the target. Unlike the two predictors, it uses all characters at once and involves no model.

### 2.8 Retention versus signal beyond Middle Chinese

A variety can predict a Sino-Xenic reading well for two reasons. It may keep the Middle Chinese contrasts that the borrowing also kept, or it may share later developments with the particular donor variety. We separate the two in three ways.

1. **Retention.** This is the chance-corrected information a variety's syllable carries about the Middle Chinese initial and rhyme class (§2.7), averaged over the two. It is descriptive, and we report its correlation with accuracy across varieties.
2. **Gain over Middle Chinese.** This is the held-out accuracy of logistic regression given the variety and the Middle Chinese label together, minus its accuracy given the label alone. A variety that only restates *Qieyun* categories adds nothing, while a variety that shares post-*Qieyun* developments with the donor, or keeps distinctions the label does not encode, adds something. This tests only signal beyond the *Qieyun* categories, so a donor whose defining contrasts the *Qieyun* already records would leave no gain here. The raw gain has a bias, since adding many one-hot features to a strong baseline costs a regularised model some held-out accuracy even when the features carry no information. We calibrate for it. For each variety, we refit the model with that variety's readings shuffled across characters (one permutation, seed 11), which keeps its inventory but removes any link to the target. The calibrated gain is the accuracy with the real variety minus the accuracy with the shuffled copy.
3. **Stratum contrast.** Go-on is generally traced to southern (Jiangnan) Chinese of the fifth and sixth centuries, and Kan-on to Tang Chang'an (Miyake 2003). For each variety we subtract its calibrated gain for Kan-on from its calibrated gain for Go-on. Raw accuracy is not compared across the two strata, because Go-on and Kan-on differ in how predictable they are from the label alone. The contrast uses modern kana spelling, and historical kana, which keeps more stratum-specific distinctions, is used only for the single-dialect scores.

### 2.9 Uncertainty

Two sources scored on the same characters are compared with a two-sided sign test on the characters exactly one of them gets right. Ninety-five per cent intervals for differences come from resampling phonetic-family groups with replacement (2,000 resamples, or 1,000 for the gains over Middle Chinese). Rank agreement between measures is Spearman's ρ across varieties.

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

## 4. Discussion

### 4.1 What the ranking says

*A southern head start, of modest size.* For a learner who already reads characters in one Chinese variety and wants to guess the Sino-Korean, Sino-Japanese or Sino-Vietnamese reading, the answer is fairly simple. Cantonese (Guangzhou) and literary Southern Min (Xiamen) share the lead for every target, with Hakka (Meixian) close behind, and in the wide panel the Yue and Pinghua varieties of Guangxi join them. Standard Mandarin is about 5 to 10 points worse. The lead is concentrated where Mandarin has lost the Middle Chinese stop and *-m* codas that all three Sino-Xenic layers kept, and on the other syllables the dialects are close.

*A second variety is worth more than the right first one.* Two dialects together are a much better key than either alone, and literary Xiamen belongs in the best pair for every target. The exact order inside the leading group is not stable, since it changes with the fold assignment and with the data source, so we do not name a single winner.

### 4.2 Shared retention and donor affinity

*The head start is inherited, as far as this test can see.* Our results support the reading of Eom (2005, 2024) and Qian (2018). The southern dialects predict the Sino-Xenic readings well because they keep contrasts that Middle Chinese had and the borrowed readings also kept, and the results give no sign that they do so by continuing the donor variety.

The *Qieyun* class label, a list of categories with no modern pronunciation at all, is a better key than any modern dialect. Adding a dialect to the label adds little, typically 1–3 points after calibration, and about as much from Beijing as from Guangzhou. Literary Xiamen, which adds up to 5 points, is the exception. The coda analysis shows which contrasts matter. Mandarin's high overall retention of Middle Chinese initials and tones does not help it where the targets depend on the codas.

*Go-on and the Wu dialects.* The one place where a donor signal might have shown is Go-on, whose Jiangnan origin is widely accepted. Wu dialects do rank much higher for Go-on than for Kan-on, but once the label is in the model, the Wu lean is no longer detectable within about 1–2 points. The Wu dialects and Go-on share old contrasts, and we found no sign that they share later innovations. This does not rule out donor affinity. Conditioning on the *Qieyun* label tests only signal beyond its categories, and the classic Go-on diagnostics (voiced obstruents, nasal initials) are already *Qieyun* categories. A sharper test would use a reconstruction of early Wu, characters whose Go-on reading departs from the *Qieyun* category, or the historical-kana targets. The same applies to the Guangxi lead for Sino-Vietnamese, in the region that borders the Red River delta (Phan 2025).

### 4.3 What a learner should use

Where a reconstruction or the *Qieyun* categories are at hand, as in dictionaries that print Middle Chinese positions, they are the better key. A learner's own dialect is the next best, and the rules in Appendix B show what to change. For a Mandarin speaker, the best gains come from the rimes, that is, from entering-tone characters (marked in many dictionaries) and the *-m*/*-n* split.

### 4.4 Limitations

- **One reading per character.** Literary readings were preferred and the first target reading was used. Characters with several readings are a small share except in Xiamen (§3.7), and the ranking does not change without them.
- **Alignment of readings.** Where a character has several readings, the first Zihui entry and the first listed target reading are not guaranteed to be the same word. Simplified-character tables lose characters whose simplified form maps to several traditional ones (for example 发 for 發 and 髮), which slightly narrows the wide panel.
- **Segmentation.** Japanese palatal glides (*kya*, *syo*) are parsed into the onset, and Vietnamese *gi* before a consonant into *g* + rime. This is consistent across sources, so it should not favour one variety, but it moves some Middle Chinese division contrasts from rime to onset.
- **Model settings.** The logistic regression uses one regularisation strength (C = 10), and the calibration uses one permutation per variety. We did not test other settings.
- **Segment strings, not features.** Onsets and rimes were matched as strings, so a near miss counts as wrong. A feature-based distance would credit partial matches, and might narrow the gaps.
- **Middle Chinese as a label.** The label is the Zihui's own classification of each character and makes no phonetic claim. A different classification, or the Guangyun position where it differs, could change the label's scores slightly.
- **Sources.** The main panel has one source, but the wide panel mixes many. The same-city check shows that the top holds across sources and the middle does not.
- **Targets from one compilation.** All four targets come from a single dictionary compilation and its order of readings. A second set of target readings, for example Sino-Korean from another dictionary, would test this.
- **Coverage.** A sweep over every dialect table in MCPDict (about a thousand) was started but is not part of this draft. It would test whether the Guangxi lead extends across the whole Yue and Pinghua area.
- **Eom (2005).** His figures come from a secondary summary and have not been checked against the original.

## 5. Conclusion

To our knowledge, this is the first study to compare 39 modern Chinese varieties, singly and in pairs, as out-of-sample keys to all three Sino-Xenic reading systems at once, with Go-on and Kan-on separated. It uses two predictors and a chance-corrected information measure under phonetic-family holdout, and separates Middle Chinese retention from signal beyond the *Qieyun* categories.

The question was how large a head start a southern variety gives over Mandarin, for which target, and from which variety. Cantonese and literary Southern Min are the best single keys to all four targets, with Guangxi Yue and Pinghua close or ahead for Sino-Vietnamese, and they beat Mandarin by about 5–10 points, mostly on stop- and *-m*-final syllables. The *Qieyun* categories beat every dialect, and modern dialects add little to them, so predictability mainly reflects shared retention of Middle Chinese contrasts. Once the *Qieyun* categories are controlled, we find little additional signal from any variety. This test cannot see donor features that the *Qieyun* categories already record, and the Guangxi lead for Sino-Vietnamese deserves a targeted test on characters whose readings depart from those categories. The southern head start that learners describe is real and modest, a second variety adds more than the choice of the first, and both come from what Middle Chinese left in each place.


## Data and code availability

All analyses run from the scripts in `code/` with fixed seeds, which are seed 1 for the fold assignment (seeds 1–5 for the fold check), seed 7 for the bootstrap, seed 3 for the information permutations and seed 11 for the shuffled control. The environment was Python 3.13 with scikit-learn, SciPy and joblib. `run_all.ps1` reruns everything from the downloaded sources. We release scores, rules and code at https://github.com/chessy795/sino-xenic-readings, archived at https://doi.org/10.5281/zenodo.24923222. The source reading tables stay with their publishers (README lists them).

## Use of AI tools

AI assistants were used throughout this study. Anthropic's Claude wrote and ran the data processing and analysis code, drafted the text, and checked references against Crossref and the ACL Anthology. Claude and Google's Gemini reviewed the draft. The author set the research question and design rules, chose the data sources, and takes full responsibility for the content.

## References

Alves, M. J. (2018). Early Sino-Vietnamese lexical data and the relative chronology of tonogenesis in Chinese and Vietnamese. *Bulletin of Chinese Linguistics, 11*(1–2), 3–33. https://doi.org/10.1163/2405478x-01101007

Beijing Daxue Zhongguo Yuyan Wenxue Xi Yuyanxue Jiaoyanshi 北京大學中國語言文學系語言學教研室 [Peking University] (1962/1989). *Hanyu fangyin zihui* 漢語方音字彙 (2nd ed.). Wenzi Gaige Chubanshe. (Original work published 1962)

Chang, K., Cui, C., Kim, Y., & Mortensen, D. R. (2022). WikiHan: A new comparative dataset for Chinese languages. In *Proceedings of the 29th International Conference on Computational Linguistics* (pp. 3563–3569). https://aclanthology.org/2022.coling-1.314/

Cheng, C.-C. (1997). Measuring relationship among dialects: DOC and related resources. *International Journal of Computational Linguistics & Chinese Language Processing, 2*(1), 41–72. https://aclanthology.org/O97-3002/

Eom, I.-S. 嚴翼相 (2005). Phonological affinity between Sino-Korean and Chinese dialects 韓國漢字音和中國方言的語音類似度. *Language and Linguistics, 6*(3), 483–498. Institute of Linguistics, Academia Sinica.

Eom, I.-S. 嚴翼相 (2024). 韓漢音的分期與中古到現代的演變. *Language and Linguistics, 25*(3), 370–394. https://doi.org/10.1075/lali.00162.eom

Hashimoto, M. J. (1978). Current developments in Sino-Vietnamese studies. *Journal of Chinese Linguistics, 6*(1), 1–26.

Im, J., & Kim, M. (2020). 廣東 粤語와 한국 한자어의 음운 비교 연구: 入聲韻, 陽聲韻을 중심으로 [A phonological comparison of Cantonese and Sino-Korean words: Entering-tone and nasal-coda rhymes]. *中國學 (Journal of Chinese Studies), 73*, 149–166. https://doi.org/10.14378/kacs.2020.73.73.8

Institute of Linguistics, Chinese Academy of Social Sciences, Institute of Ethnology and Anthropology, Chinese Academy of Social Sciences, & Language Information Sciences Research Centre, City University of Hong Kong. (2012). *Zhongguo yuyan dituji* 中國語言地圖集 (2nd ed.), *Hanyu fangyan juan* 漢語方言卷. Commercial Press.

Lai, Y. (2024). Mutual predictiveness of sound correspondences for reconstruction and language subgrouping: The case of Gyalrongic preinitials. *Diachronica, 41*(5), 635–677. https://doi.org/10.1075/dia.23025.lai

Lee-Kim, S.-I., Ren, X., & Mok, P. (2021). Phonological similarity effects in cross-script word processing: Evidence from Sino-Korean word processing by Cantonese learners. *The Mental Lexicon, 16*(2–3), 325–361. https://doi.org/10.1075/ml.20001.lee

Lexibank. *beidazihui*: Hanyu Fangyin Zihui (CLDF dataset), CC BY 4.0. https://github.com/lexibank/beidazihui

List, J.-M., Vylomova, E., Forkel, R., Hill, N., & Cotterell, R. (2022). The SIGTYP 2022 shared task on the prediction of cognate reflexes. In *Proceedings of the 4th Workshop on Research in Computational Linguistic Typology and Multilingual NLP* (pp. 52–62). https://doi.org/10.18653/v1/2022.sigtyp-1.7

Liu, Y., Shi, S., Zhou, Y., & Zhang, X. (2026). Would LLMs be good historical linguists and Chinese dialect learners? In *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)* (pp. 18231–18256). https://doi.org/10.18653/v1/2026.acl-long.831

Luo, X., & Sun, W. (2025). Phonetic reconstruction of the consonant system of Middle Chinese via mixed integer optimization. *Transactions of the Association for Computational Linguistics, 13*, 424–441. https://doi.org/10.1162/tacl_a_00742

Luo, X., Yang, Y., & Sun, J. (2018). A study on the Korean and Chinese pronunciation of Chinese characters and learning Korean as a second language. In *Proceedings of the 32nd Pacific Asia Conference on Language, Information and Computation (PACLIC 32)*. https://aclanthology.org/Y18-1050/

Luo, X., Yang, Y., Sun, J., & Chen, N. (2019). Correspondence between the Korean and Mandarin Chinese pronunciations of Chinese characters: A comparison at the sub-syllabic level. *Buckeye East Asian Linguistics, 4*, 46–56.

MaigoAkisame. (2016). *MCPDict* (漢字古今中外讀音查詢) [Android application and database]. https://github.com/MaigoAkisame/MCPDict

Miyake, M. H. (2003). *Old Japanese: A phonetic reconstruction*. RoutledgeCurzon.

Moberg, J., Gooskens, C., Nerbonne, J., & Vaillette, N. (2007). Conditional entropy measures intelligibility among related languages. In *Proceedings of the 17th Meeting of Computational Linguistics in the Netherlands (CLIN17)* (pp. 51–66). LOT.

Nguyen, M., Ngo, G. H., & Chen, N. F. (2018). Multimodal neural pronunciation modeling for spoken languages with logographic origin. In *Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing* (pp. 2916–2922). https://doi.org/10.18653/v1/d18-1320

Nguyen, X. V., Epps, J., & Bailey, J. (2010). Information theoretic measures for clusterings comparison: Variants, properties, normalization and correction for chance. *Journal of Machine Learning Research, 11*, 2837–2854. https://jmlr.org/papers/v11/vinh10a.html

osfans. (2026). *MCPDict* (漢字音典), release of 7 December 2026 [Android application and database]. https://github.com/osfans/MCPDict

Pang, P. (2026). Is Cantonese a better guide than Mandarin to Korean and Japanese character readings? A five-language comparison [Preprint v0.6]. Zenodo. https://doi.org/10.5281/zenodo.24896901

Phan, J. D. (2025). *Lost tongues of the Red River: Annamese Middle Chinese & the origins of the Vietnamese language*. Harvard University Asia Center. https://doi.org/10.2307/jj.38479236

Pulleyblank, E. G. (1984). *Middle Chinese: A study in historical phonology*. UBC Press. https://doi.org/10.59962/9780774854580

Qian, Y. (2018). *A study of Sino-Korean phonology: Its origin, adaptation and layers*. Routledge. https://doi.org/10.4324/9781315279817

Unicode Consortium. (2026). *Unicode Standard Annex #38: Unicode Han Database (Unihan)*, Unicode 18.0. https://www.unicode.org/reports/tr38/

## Appendix A. The 21 MCPDict tables in the wide panel

The selection rule (§2.1) takes, for each Language Atlas of China (2nd ed.) subgroup absent from the Zihui, the published, non-island table with the highest coverage of the base set (at least 85%). Source titles as given in MCPDict.

| variety | Atlas subgroup (MCPDict) | source |
|---|---|---|
| Harbin (哈爾濱) | 東北官話－哈阜片－肇撫小片 | 《哈尔滨市志》 |
| Anqiu (Linghe) (安丘凌河) | 膠遼官話－青萊片－膠蓮小片 | 《凌河方言语音研究》 |
| Tianzhu (天祝) | 蘭銀官話－河西片 | 《语言接触视域下甘肃华藏寺镇汉语方言研究》 |
| Jinhua (金華) | 吳語－金衢片 | 《吴语婺州方言研究》 |
| Songyang (松陽) | 吳語－上麗片－麗水小片 | 《松阳县志》 |
| Shexian (Sanyang) (歙縣三陽) | 徽語－績歙片 | 《歙县(三阳)方言语音研究》 |
| Dongxiang (Maxu) (東鄉馬圩) | 贛語－撫廣片 | 《东乡县马圩镇方言同音字汇》 |
| Shanghang (上杭) | 客家話－汀州片 | 《上杭城关客家话研究》 |
| Xinfeng (Daqiao) (信豐大橋) | 客家話－雩信片 | 《信丰县（大桥镇）客家方言语音研究》 |
| Jiangmen (Zilai) (江門紫萊) | 粤語－四邑片 | 《廣東江門紫萊本地話音系》、母語者製表 |
| Yangjiang (陽江) | 粤語－高陽片 | 《广东阳江话研究》《广东两阳粤语语音研究》 |
| Mengshan (Chentang) (蒙山陳塘) | 粤語－勾漏片 | 《广西蒙山粤语研究》 |
| Pingnan (Daxin) (平南大新) | 粤語－邕潯片 | 《广西平南大新话音系》 |
| Lingshan (Luwu) (靈山陸屋) | 粤語－欽廉片 | 《广西钦州钦廉片方言音韵研究》 |
| Nanning (Laokou) (南寧老口) | 平話和土話－桂南片 | 《桂南平话语音历史层次研究》 |
| Jian'ou (建甌) | 閩語－閩北片－建甌小片 | 《建瓯话音档》 |
| Shaxian (Gaizhu) (沙縣蓋竹) | 閩語－閩中片 | 《闽北、闽中方言语音研究》 |
| Xianyou (仙遊) | 閩語－莆仙片 | 《仙游县方言志》 |
| Leizhou (雷州) | 閩語－雷州片 | 《雷州音字典》《雷州方言词典》《粤西闽语音变研究》《粤西闽语雷州话研究》 |
| Wenchang (Jinshan) (文昌錦山) | 閩語－瓊文片－文昌小片 | 《海南文昌锦山方言语音研究》 |
| Shunchang (順昌) | 閩語－邵將片－將樂小片 | 《顺昌县志·方言》 |

Note. Jiangmen (Zilai) is listed in MCPDict with a published phonology and a native-speaker character table compiled from it. We kept it because its source list includes a published work, but it is the one composite table in the panel.

## Appendix B. Readable correspondence rules (generated by code/export_rules.py)

These are simplified one-part summaries (source onset or rime to target onset or rime, without the tone conditioning and back-off of the scored lookup model in §2.6), fitted in-sample, meant for reading and not used in scoring. They were trained on all 2,214 main-panel characters. Each row gives, for one source value, the most common target value, the number of characters with that source value, and the share of them the rule gets right. The 15 most frequent source values are shown, and the full rule sets are in work/rules.json.
Two examples (Sino-Korean rimes) are shown, and all other rule tables are in the supplement (paper/supplement_rules.md).

**Guangzhou rime → Sino-Korean rime** (all rules together right on 62% of characters)

| source | target | characters | right |
|---|---|---|---|
| ou | o | 112 | 85% |
| ɪŋ | yeong | 108 | 45% |
| au | u | 106 | 77% |
| uŋ | ong | 98 | 71% |
| i | i | 91 | 51% |
| in | eon | 81 | 48% |
| an | in | 72 | 47% |
| yn | won | 71 | 28% |
| ɔŋ | ang | 70 | 91% |
| ai | e | 69 | 32% |
| ei | i | 67 | 96% |
| iu | yo | 63 | 49% |
| œy | u | 63 | 30% |
| œŋ | ang | 61 | 72% |
| a:n | an | 60 | 80% |

**Beijing rime → Sino-Korean rime** (all rules together right on 50% of characters)

| source | target | characters | right |
|---|---|---|---|
| u | o | 181 | 41% |
| i | i | 176 | 34% |
| ian | yeon | 127 | 32% |
| an | an | 122 | 50% |
| au | o | 108 | 80% |
| iŋ | yeong | 88 | 57% |
| əŋ | eung | 78 | 26% |
| aŋ | ang | 77 | 94% |
| uŋ | ong | 76 | 74% |
| ai | ae | 73 | 77% |
| ʅ | i | 72 | 53% |
| iau | yo | 69 | 59% |
| uei | wi | 68 | 34% |
| ɤ | a | 65 | 28% |
| ou | u | 64 | 84% |
