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
