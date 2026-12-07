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
