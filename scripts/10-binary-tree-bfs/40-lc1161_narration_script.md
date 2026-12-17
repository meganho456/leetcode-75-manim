# 1161. Maximum Level Sum of a Binary Tree — Narration Script & Segment Manifest

Video: `lc1161_maximum_level_sum_voiceover.mp4` (1920×1080@30; exact
duration in the batch REVIEW.md)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 210 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.3 | 4.6 | Title / hook | Maximum Level Sum of a Binary Tree. Add up each level: which level wins? |
| 02 | 5.7 | 6.5 | Example, levels count from 1 | Levels are numbered from one, starting at the root. Our tree's levels sum to five, ten, minus two, and thirteen. |
| 03 | 15.1 | 6.4 | Intuition: sum, compare, move down | Breadth-first search hands us one level at a time. Sum it, compare it with the best so far, then move down. |
| 04 | 22.0 | 5.5 | Levels 1–2 | Level one sums to five, so it leads. Level two is two plus eight, ten, and takes the lead. |
| 05 | 36.8 | 8.5 | Level 3: negative sum | Level three is minus six, minus one, four, and one: minus two in total. Negative levels simply lose; the best stays level two. |
| 06 | 47.4 | 6.7 | Level 4 wins | Level four is seven plus six, thirteen. That beats ten, so the answer is level four, counted from one. |
| 07 | 61.9 | 8.2 | Edge cases: single, all-negative, tie | Edge cases: one node means level one. All-negative trees still pick the least negative level. And ties keep the smallest level. |
| 08 | 80.5 | 7.2 | Code: best starts at −inf | In code, track the level number, the best level, and the best sum, starting at minus infinity so any real sum wins. |
| 09 | 90.7 | 8.0 | Code: strictly greater updates | Sum each level as you pop it, queueing children for the next round. Update only on strictly greater, so ties keep the earlier level. |
| 10 | 99.6 | 7.4 | Complexity / recap | Each node is visited once: big O of n time, big O of w space. Sum the level, beat the best, move down. |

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
  Segments 04, 06 and 07 finish several seconds before the next beat
  while the animation plays out under captions.
- Problem statement is paraphrased in our own words; examples and code are
  our own.
- Review-before-publish only: nothing has been uploaded or published.
