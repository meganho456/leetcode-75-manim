# 2542. Maximum Subsequence Score — Narration Script & Segment Manifest

Video: `lc2542_maximum_subsequence_score_voiceover.mp4` (1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 193 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.8 | Title / hook | Maximum Subsequence Score. Pick k pairs to maximize the sum of one array, times the minimum of the other. |
| 02 | 7.5 | 6.6 | Example: (2+3+5) × 2 = 20 | Here k is three. Choosing pairs with values two, three, and five gives sum ten, minimum two, score twenty. |
| 03 | 18.8 | 6.4 | Intuition: fix the minimum, sort descending | The trick: fix who sets the minimum. Sort pairs by the second value, descending, and sweep left to right. |
| 04 | 30.0 | 6.1 | Sweep fills heap, score 18 | Seen pairs all have second values at least the current one. The first three fill the heap: score eighteen. |
| 05 | 44.0 | 7.5 | Push 5 evict 1, score 20 | A min-heap keeps the three largest first values seen. When five arrives, one is evicted, and the score jumps to twenty. |
| 06 | 51.6 | 7.0 | Minimum 1, score 12, best stays | The minimum drops to one and the score falls to twelve. Every choice is judged when its smallest second value arrives. |
| 07 | 60.1 | 6.9 | Edge: k=n, equal minimums | If k equals n, there is only one choice. Equal minimums can arrive in any order; the minimum is unchanged. |
| 08 | 72.3 | 5.8 | Code: sort, push, pop | In code: sort the pairs, push each first value, and pop the smallest whenever the heap exceeds k. |
| 09 | 85.2 | 6.0 | Code: score update | Once k values are kept, score equals their sum times the current second value. Keep the maximum. |
| 10 | 94.1 | 6.6 | Complexity / recap | Sorting dominates: big O of n log n time. Sort by the minimum; let the heap keep the best partners. |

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
