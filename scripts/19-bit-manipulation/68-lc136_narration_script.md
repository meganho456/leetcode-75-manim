# 136. Single Number — Narration Script & Segment Manifest

Video: `lc136_single_number_voiceover.mp4` (95.7s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 198 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.7 | Title / hook | Single Number. Every value appears exactly twice, except one. Find the loner, without counting anything. |
| 02 | 7.6 | 6.6 | Example [7,3,5,3,7], loner 5 | Take seven, three, five, three, seven. The sevens pair up, the threes pair up, and five is left standing alone. |
| 03 | 15.2 | 7.3 | XOR bit rules | Exclusive or, written X O R, compares bits column by column: same bits give zero, different bits give one. |
| 04 | 22.9 | 7.6 | x^x=0 and x^0=x bitwise | So any number X O R itself is zero in every column, and X O R with zero leaves a number completely unchanged. |
| 05 | 31.1 | 7.4 | Accumulator 0^7=7, 7^3=4 | Fold the list into one accumulator. Start at zero, X O R seven gives seven, then X O R three gives four. |
| 06 | 38.8 | 9.0 | 4^5=1, 1^3=2, 2^7=5 | Next, X O R five gives one, X O R three gives two, and X O R seven gives five. Both pairs cancelled; the loner remains. |
| 07 | 52.5 | 7.2 | Edge cases: single, zero, negatives | A single element is its own answer, and zero can be the loner too. Negative values work the same way in Python. |
| 08 | 63.4 | 4.5 | Code: ans=0 | In code, start an accumulator at zero, the identity that changes nothing. |
| 09 | 69.2 | 7.1 | Code: ans ^= x, return ans | X O R every number into it, one by one. Paired values cancel wherever they sit, so return the accumulator. |
| 10 | 79.9 | 7.3 | Complexity / recap | One pass gives linear time and constant extra space, beating a hash set. Pairs vanish; the single number survives. |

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
