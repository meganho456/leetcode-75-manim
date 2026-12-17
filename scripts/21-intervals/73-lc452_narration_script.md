# 452. Minimum Number of Arrows to Burst Balloons — Narration Script & Segment Manifest

Video: `lc452_minimum_number_of_arrows_to_burst_balloons_voiceover.mp4` (106.3s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 203 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 8.1 | Title / hook | Minimum Number of Arrows to Burst Balloons. Each balloon spans an interval; one vertical arrow bursts every balloon it passes through. |
| 02 | 9.9 | 9.3 | Example: arrows at 5 and 12 burst 5 balloons | Five balloons: two-to-five, one-to-seven, and four-to-eight share a common stretch, and eleven-to-twelve sits inside ten-to-thirteen. Two arrows suffice. |
| 03 | 19.5 | 8.1 | Intuition: shoot at earliest end | Greedy idea: shoot as far right as safely possible. The earliest balloon end is the rightmost point that still bursts that balloon. |
| 04 | 28.7 | 8.0 | Sort by end: 5,7,8,12,13 | Sort balloons by end: two-five, one-seven, four-eight, eleven-twelve, ten-thirteen. Track the overlap shared by the current group. |
| 05 | 37.0 | 8.5 | Overlap [2,5] stays, then shrinks to [4,5] | Start with two-five. One-seven overlaps it fully, so the shared stretch stays two to five. Four-eight shrinks that stretch to four to five. |
| 06 | 47.1 | 8.4 | Arrow at min end 5; new group, arrow at 12 | Shoot at five, the smallest end, and one arrow bursts three balloons. Eleven-twelve starts later, so shoot again at twelve: two arrows total. |
| 07 | 60.3 | 8.1 | Edge cases: single, touching, separate | Edge cases: one balloon needs one arrow, touching balloons share an endpoint, and fully separate balloons each need their own arrow. |
| 08 | 71.2 | 5.7 | Code: sort by end, arrow_x = -inf | In code, sort by end, then remember where the current arrow sits, starting before every balloon. |
| 09 | 79.8 | 6.6 | Code: start>arrow_x fires new arrow at end | If a balloon starts after that arrow, fire a new one at its end. Otherwise, the current arrow already bursts it. |
| 10 | 90.5 | 7.9 | Complexity / recap | Sorting dominates at n log n time, with constant extra space beyond the sort. Always shoot at the earliest ending balloon. |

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
