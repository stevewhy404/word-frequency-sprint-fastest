[![make.fun · u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae](https://make.fun/badge/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae)
[![rank](https://make.fun/badge/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae/stevewhy404/word-frequency-sprint-fastest/rank.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae)
[![reward](https://make.fun/badge/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae/stevewhy404/word-frequency-sprint-fastest/reward.svg)](https://make.fun/bounty/u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae?utm_source=github&utm_medium=readme&utm_campaign=u-jolly-walrus-51-7365-word-frequency-sprint-fastest-fb303fae)

# Word Frequency Sprint: Fastest Word Counter

`main.py` (Python 3.13, standard library only) reads the single text file in `/input` and writes the 100 most frequent words with their counts to `/output/<id>.out` — one `word count` line each, most frequent first, ties in alphabetical order.

A word is a maximal run of ASCII letters; counting is case-insensitive and every other byte is a separator. Speed comes from working on bytes in C: one `bytes.translate` pass maps every non-letter byte to a space and folds A–Z to a–z at the same time, `bytes.split` tokenises, `collections.Counter` counts, and two C-level sorts (by word, then a stable sort by count descending) leave equal counts in alphabetical order.

Verified on the kit's public examples: all three byte-exact — ex1-brief in 36 ms, p1-practice (8 MB) in 408 ms, p2-edges in 81 ms — and two runs of p1-practice are byte-identical.
