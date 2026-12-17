# 547. Number of Provinces — Narration Script & Segment Manifest

Video: `lc547_number_of_provinces_voiceover.mp4` (113.9s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 234 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.8 | Title / hook | Number of Provinces. Cities are linked directly or through other cities. How many separate connected groups are there? |
| 02 | 7.8 | 9.6 | Example: symmetric adjacency matrix | The matrix entry in row eye, column jay is one when cities eye and jay are directly linked. The matrix is symmetric, and every city links to itself. |
| 03 | 18.0 | 8.3 | Intuition: one DFS launch per province | A province is one connected component. Each time depth-first search starts on an unvisited city, we have found one more province. |
| 04 | 27.3 | 7.5 | Flood province one: 0, 1, 3, 4 | Start at city zero. Its links reach city one, which reaches three, which reaches four, so all four flood into one province. |
| 05 | 45.8 | 8.2 | City 2 unvisited: second province | Scanning onward, city two is still unvisited. That means no path connects it to the first group, so the province count rises to two. |
| 06 | 54.2 | 7.3 | City 2 floods alone; answer 2 | City two has only its self-link, so its search ends immediately. Every city is now visited, and the answer is two. |
| 07 | 62.8 | 9.1 | Edge cases: all isolated, all connected | If no cities link to each other, every city is its own province. If the graph is fully connected, one search visits everything and the answer is one. |
| 08 | 78.9 | 7.6 | Code: DFS scans matrix row | In code, keep a visited set and a province counter. The depth-first search marks a city, then scans its whole matrix row. |
| 09 | 89.3 | 9.4 | Code: outer loop counts launches | Whenever a linked neighbor is unvisited, recurse into it. The outer loop launches a new search only from an unvisited city, adding one province each time. |
| 10 | 99.3 | 8.5 | Complexity / recap | Scanning every matrix row costs big O of n squared time. The visited set and recursion stack use big O of n extra space. |

Audio for each segment is in `narration_segments_kokoro/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced final was
made by delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, true-peak ceiling −1.5 dB), and copying the rendered video
stream unchanged (AAC 160k audio).

## Regenerating narration later

The numbered segments and this manifest are kept so the narration can be
regenerated with the same (or another) synthetic voice engine if needed:
synthesize each segment above as its own file named `01`, `02`, … `10`,
aiming roughly for the durations above (±1 second is fine), then
loudness-normalize, place each at its start time, and re-mux onto the same
video — the picture does not need to be re-rendered. No voice cloning is
set up or used. Synthetic-voice disclosure should accompany any published
video.

## Notes

- Keep this manifest with the video: it is the single source of truth for
  what is said, when, and which file replaces which segment.
- Sync is beat-level: a segment may start a second or so before or after
  the exact visual it describes; on-screen captions carry the exact beat.
- Problem statement is paraphrased in our own words; examples and code are
  our own.
- Review-before-publish only: nothing has been uploaded or published.
