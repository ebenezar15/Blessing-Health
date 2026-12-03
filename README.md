# The Blessing & Divine Health

An interactive study app on Kenneth and Gloria Copeland's teaching about THE BLESSING and divine health. It is built from the PDFs in this repository and the sermon playlist [“The Blessing, Kenneth Copeland”](https://www.youtube.com/playlist?list=PLdUPkCvr73fBLoR-Kh-6xnxeI9W5NAr1f).

Open `index.html` in any browser. It is a single file with no build step required.

## What's inside the app

| Chapter | What it does |
|---|---|
| Story | Scrollable timeline of THE BLESSING from Genesis 1:28 to Galatians 3:29 |
| Exchange | Interactive diagram of the threefold curse and threefold blessing at the Cross, plus a Hebrew word study (Gen 3:17 / Prov 10:22) |
| The Series | The 22 transcribed messages regrouped into 13 renamed lessons in four movements. Each lesson has teaching points from the transcripts, links to its source videos, a “check it yourself” note, and its own animated diagram |
| Two Systems | A seven-part study of “The BLESSING System vs. Babylonian System” (2022) and “Covenant Abundance of All Things” (1998): Babel vs the blessing, James 3’s helm and kindling, covenant law, an abundance scale from $1 to a googol, Deuteronomy 28 by area of life, the one anointing, the hundredfold both ways, Isaiah 53–55, and a practice lab of eight real cases with a daily habit tracker |
| Divine Health | Proverbs 4:20–22 as a prescription label with a daily checklist, Gloria Copeland's five chapters as a process, and flip cards of healing scriptures |
| Prosperity Map | Radial mind map: source, purpose, laws, practice, guardrails, results |
| How to Receive | Flowchart of hear → believe → speak → act → stand → receive |
| The Data | Charts computed from the corpus: most-cited verses, books cited, theme heatmap, source sizes |
| Objections | 27 objections, each with the strawman to drop, the teaching's answer and the counter-texts to weigh. Searchable and filterable |
| Practice | Confession builder (now with Identity and Love areas from the series) and a 15-question quiz |

## Repository layout

- `index.html`: the standalone app
- `app/src.html`: app source. Run `python3 app/build.py` after editing; it injects `data/corpus-stats.json` and writes `index.html` and `app/artifact.html`
- `transcripts/`: 24 sermon transcripts from YouTube caption tracks, one Markdown file per video (24 and 25 come from auto-generated captions, so their wording is rougher)
- `data/corpus-stats.json`: verse-citation and theme counts used by the charts
- `*.pdf`: the source books

## Notes on the sources

- Video 1 (“2016 Southwest Believers' Convention: THE BLESSING Power in You”) has no caption track, so it was not transcribed.
- Videos 20 and 23 are the same message uploaded twice.
- *Managing God's Mutual Funds* is the same book as *Blessed to Be a Blessing* under its earlier title. It is excluded from the citation totals so it isn't counted twice.
- Verse counts match written references such as “Mark 11:23”. Sermon captions rarely write references that way, so the sermons contribute few citations to those charts.
