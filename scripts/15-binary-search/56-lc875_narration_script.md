# 875. Koko Eating Bananas — Narration Script & Segment Manifest

Video: `lc875_koko_eating_bananas_voiceover.mp4` (102.5s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 197 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.5 dB (measured −16.08 LUFS, true peak −1.43 dBTP).
Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.3 | 6.57 | Title / hook | Koko Eating Bananas. One pile per hour at most: find the slowest speed that still finishes in time. |
| 02 | 7.3 | 6.27 | Example piles [4,7,11], h=8, k=4 | Piles of four, seven, and eleven, with eight hours. Four bananas per hour works, and nothing slower does. |
| 03 | 13.9 | 9.81 | Intuition: monotonic feasibility | Feasibility is monotonic: too slow, too slow, then fast enough forever. Binary search that boundary, checking a speed by summing rounded-up hours. |
| 04 | 25.0 | 7.42 | Check k=6: 5h feasible, hi=6 | Mid speed six: one, plus two, plus two, is five hours. Feasible, so high drops to six; maybe slower works. |
| 05 | 33.9 | 5.57 | Check k=3: 9h infeasible, lo=4 | Try three: two, plus three, plus four, is nine hours. Too slow, so low rises to four. |
| 06 | 42.9 | 7.04 | Check k=5 feasible, then k=4 answer | Five works in six hours, so high drops to five. Then four works too, and since three failed, four is the answer. |
| 07 | 58.0 | 8.73 | Edge: h=#piles / one pile / plenty of time | Edge cases: hours equal to the pile count forces the maximum pile; one pile divides evenly; plenty of time allows speed one. |
| 08 | 68.4 | 7.38 | Code: bounds + ceiling-division check | In code, search speeds from one to the largest pile. The check sums ceiling divisions, because partial hours round up. |
| 09 | 77.9 | 6.44 | Code: feasible keep mid, else lo=mid+1 | If a speed is feasible, keep it as a candidate and try slower. If not, discard it and everything slower. |
| 10 | 87.1 | 6.74 | Complexity / recap | Each check scans all piles, and we try log max speeds: n log max time, constant extra space. |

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
