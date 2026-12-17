# 374. Guess Number Higher or Lower — Narration Script & Segment Manifest

Video: `lc374_guess_number_voiceover.mp4` (1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**, speed 1.0). It is
**not** Megan's voice and not a clone of it. No Aria, no voice cloning.
Script: 223 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.68 | Title / hook | Guess Number Higher or Lower. A secret number hides between one and n, and every guess tells you which way to move. |
| 02 | 7.57 | 7.53 | Example n=20 pick=13, guess API | Say n is twenty and the secret pick is thirteen. You can see it, but the algorithm only hears higher, lower, or correct. |
| 03 | 17.2 | 7.98 | Intuition: middle discards half | Guessing one by one could take twenty tries. Instead, guess the middle: whichever answer comes back, half the candidates disappear. |
| 04 | 25.53 | 7.68 | lo=1 hi=20 mid=10 too low | Start with low one, high twenty. The middle is ten. Guess ten returns one, meaning the pick is higher, so low becomes eleven. |
| 05 | 36.57 | 9.02 | mid=15 too high, mid=12 too low | Now the middle of eleven and twenty is fifteen: too high, so high drops to fourteen. Next, twelve is too low, and low rises to thirteen. |
| 06 | 55.43 | 7.72 | mid=13 found, invariant | Low and high close in on thirteen. Guess it, the answer is zero, and we return thirteen. The pick was never eliminated. |
| 07 | 66.33 | 8.66 | Edge: n=1, endpoints, safe midpoint | If n is one, the first guess must hit. Picks at either end still work, and this midpoint formula avoids overflow in fixed-width languages. |
| 08 | 76.9 | 6.59 | Code: interval loop | In code, keep low and high as the live interval, and loop while low does not pass high, guessing each midpoint. |
| 09 | 86.03 | 7.87 | Code: branch on reply sign | A negative reply means your guess was too high, so move high down. A positive reply moves low up. Zero means return. |
| 10 | 95.13 | 7.98 | Complexity / recap | Each guess halves the interval: big O of log n time, constant extra space. Never search what feedback already eliminated. |

Audio for each segment is in `narration_segments_kokoro/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced final was
made by delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, true-peak ceiling −1.5 dB), padding audio to the full
video length, and copying the rendered video stream unchanged (AAC 160k).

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
