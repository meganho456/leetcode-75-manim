# 435. Non-overlapping Intervals — Narration Script & Segment Manifest

Video: `lc435_non_overlapping_intervals_voiceover.mp4` (107.0s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 210 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 7.7 | Title / hook | Non-overlapping Intervals. Given a set of intervals, remove as few as possible so that none of the remaining ones overlap. |
| 02 | 9.6 | 7.5 | Example: keep [1,3][3,5][5,7], remove 3 | Here are six intervals. Keeping one to three, three to five, and five to seven works, so three removals are enough, and optimal. |
| 03 | 18.9 | 7.6 | Intuition: earliest end leaves most room | The greedy idea: always keep the interval that ends earliest. Finishing sooner can never leave less room for everything after it. |
| 04 | 29.3 | 7.1 | Sort by end: 3,4,5,6,7,7 | So sort by end time. One-three, two-four, three-five, four-six, five-seven, and the long one-seven comes last. |
| 05 | 38.1 | 9.9 | Keep [1,3], remove [2,4], keep touching [3,5] | Keep one-three; the last kept end is three. Two-four starts before three, so remove it. Three-five starts exactly at three: touching is allowed, so keep it. |
| 06 | 48.3 | 8.9 | Remove [4,6], keep [5,7], remove long [1,7] | Four-six starts before five, so remove it. Five-seven touches at five, keep it. The long one-seven starts before seven, so remove it too. |
| 07 | 60.9 | 9.5 | Edge cases: single, identical, touching | Edge cases: one interval needs no removals. Identical intervals overlap, so keep only one. Touching endpoints never count as overlapping. |
| 08 | 71.6 | 6.8 | Code: sort by end, kept_end = -inf | In code, sort by the end value, then track the end of the last interval we kept, starting at negative infinity. |
| 09 | 80.5 | 6.8 | Code: start>=kept_end keep, else removal | For each interval, if its start is at least the last kept end, keep it and update. Otherwise, count one removal. |
| 10 | 91.2 | 8.0 | Complexity / recap | Sorting dominates: n log n time, and constant extra space beyond the sort. Earliest finish first leaves maximum room. |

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
