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
