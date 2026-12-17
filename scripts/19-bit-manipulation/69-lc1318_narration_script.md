# 1318. Minimum Flips to Make a OR b Equal to c — Narration Script & Segment Manifest

Video: `lc1318_minimum_flips_voiceover.mp4` (108.8s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 200 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 7.2 | Title / hook | Minimum Flips to Make a OR b Equal to c. Flip bits in a or b until their bitwise OR matches c exactly. |
| 02 | 8.0 | 6.3 | Example a=6,b=5,c=10, answer 4 | Take a equals six, b equals five, and c equals ten. In binary, we will need four flips in total. |
| 03 | 15.5 | 6.7 | Intuition: columns independent | The key insight: bit columns never interact. Each column can be judged, and fixed, completely on its own. |
| 04 | 23.3 | 6.0 | c=1 cases: both zero costs 1 | If c has a one, the OR must be one. When both a and b are zero, flip either one: that costs one. |
| 05 | 34.4 | 6.4 | c=0 cases: both ones cost 2 | If c has a zero, both bits must be zero. One stray one costs one flip; two ones cost two flips. |
| 06 | 45.8 | 6.3 | Walk columns 1+2+0+1=4 | Now walk the columns. One plus two, plus zero, plus one. The running total reaches four flips. |
| 07 | 61.7 | 7.3 | Edge cases: matching, zeros, wide c | Edge cases: already matching costs zero. Zeros are fine, and we only need enough bits to cover the largest number. |
| 08 | 71.2 | 5.8 | Code: lowest bits while loop | In code, loop while any number still has bits, reading the lowest bit of a, b, and c each round. |
| 09 | 80.7 | 7.6 | Code: two rules, shift right | Apply the two rules: c one with both zero adds one; c zero adds however many ones are present. Then shift right. |
| 10 | 92.1 | 6.3 | Complexity / recap | At most thirty-one columns, so constant time and constant space. Judge every column on its own. |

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
