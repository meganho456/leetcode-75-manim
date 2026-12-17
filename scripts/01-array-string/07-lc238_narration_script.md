# 238. Product of Array Except Self — Narration Script & Segment Manifest

Video: `lc238_product_of_array_except_self_voiceover.mp4` (128.6s, 1920×1080@30)
Silent/captioned final: `lc238_product_of_array_except_self.mp4`
Placeholder voice: **Aria** — a clear feminine synthetic voice, used only as a
placeholder. It is **not** an imitation or clone of Megan's voice.
Script: 10 segments, written to be spoken (numbers spelled as they sound).
Review-before-publish only — nothing has been uploaded or published.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.6 | 5.8 | Title / hook | Product of Array Except Self: for each position, multiply together all the other numbers. |
| 02 | 6.8 | 7.4 | Example / rule | One, two, three, four becomes twenty-four, twelve, eight, six, and division is not allowed. |
| 03 | 15.2 | 6.6 | Intuition setup | Zoom into index two, the three. Everything left multiplies to two; everything right is four. |
| 04 | 23.2 | 5.4 | Intuition payoff | Multiply the two sides: two times four is eight. That works at every index. |
| 05 | 34.5 | 5.8 | Pass 1 (prefix) | Pass one goes left to right, storing each left product: one, one, two, six. |
| 06 | 53.0 | 4.9 | Pass 2 (suffix) | Pass two walks backwards, carrying the right product and multiplying it in place. |
| 07 | 67.5 | 5.9 | Main result | Each cell now combines its left and right products: twenty-four, twelve, eight, six. |
| 08 | 75.4 | 7.2 | Edge case (zero) | With a zero in the array, every slot that includes the zero becomes zero, but the zero's own slot gets nine. |
| 09 | 100.0 | 7.7 | Code | In code, the first loop stores left products; the second multiplies in right products. That line is left times right. |
| 10 | 114.5 | 7.4 | Complexity / recap | Two passes, so linear time and constant extra space besides the output. Left times right; never divide. |

Placeholder audio for each segment is in `narration_segments_placeholder/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced video was made
by delaying each segment to its start time, mixing, loudness-normalizing
(two-pass loudnorm, −16 LUFS target; measured −16.2 LUFS integrated,
true peak −1.4 dB, max volume −1.4 dB — no clipping), and copying the
silent video stream unchanged (AAC 160k audio).

## Swapping in Megan's voice later

Record each segment above as its own file (`01`, `02`, … `10`; m4a/wav/mp3),
quiet room, phone about a hand's width from her mouth, ~0.5s silence at each
end, aiming roughly for the durations above (±1s is fine). Then trim,
loudness-normalize, place each segment at its start time (nudging if her pace
differs), and re-mux onto the same silent video — no re-render needed.
Voice cloning would need Megan's explicit consent and is not set up.

## Notes

- Example shown: `nums = [1, 2, 3, 4]` → `[24, 12, 8, 6]`, no division.
  Pass 1 stores left products `[1, 1, 2, 6]`; pass 2 folds in a running
  right product in place. Edge case: `[-1, 1, 0, -3, 3]` → `[0, 0, 9, 0, 0]`
  (only the zero's slot, `(-1 × 1) × (-3 × 3) = 9`, escapes the zero).
- O(n) time (two passes), O(1) extra space besides the output array.
- Unit tests run before rendering (all pass): `[1,2,3,4]` → `[24,12,8,6]`;
  `[-1,1,0,-3,3]` → `[0,0,9,0,0]`; `[2,3]` → `[3,2]`; `[0,0]` → `[0,0]`;
  `[-2,-3,4]` → `[-12,-8,6]`.

## Kokoro re-voice (Dec 16, 2026) — public-series voice

Evon approved switching the public series from Aria (no documented
commercial-use grant; Aria versions are **private review only — do not
publish**) to **Kokoro (af_heart), a generic synthetic English voice**
(Kokoro-82M, Apache-2.0 weights/code). It is not Megan's voice and not a
clone or imitation of it; Megan did not record this narration.

Public file: `lc238_product_of_array_except_self_voiceover_kokoro.mp4` — same picture stream copied unchanged, narration
regenerated from the exact segment text above at speed 1.0, placed at the
same start times, loudness-normalized (−16 LUFS target, true-peak ceiling
−1.5 dB). Kokoro segments are in `narration_segments_kokoro/` (`01.mp3` …
`10.mp3`); Aria segments remain in `narration_segments_placeholder/`.

| # | Start (s) | Aria duration (s) | Kokoro duration (s) | Speed |
|---|-----------|-------------------|---------------------|-------|
| 01 | 0.6 | 5.8 | 5.53 | 1.0 |
| 02 | 6.8 | 7.4 | 5.17 | 1.0 |
| 03 | 15.2 | 6.6 | 5.58 | 1.0 |
| 04 | 23.2 | 5.4 | 4.73 | 1.0 |
| 05 | 34.5 | 5.8 | 4.68 | 1.0 |
| 06 | 53.0 | 4.9 | 4.49 | 1.0 |
| 07 | 67.5 | 5.9 | 4.83 | 1.0 |
| 08 | 75.4 | 7.2 | 6.96 | 1.0 |
| 09 | 100.0 | 7.7 | 7.32 | 1.0 |
| 10 | 114.5 | 7.4 | 6.87 | 1.0 |

No segment overran its beat window and no speed adjustment was needed;
Kokoro generally runs slightly shorter than Aria, leaving a little more
silence before the next beat. Pronunciation was not verified by ear —
check letter sequences and code terms before publishing.
