# 2336. Smallest Number in Infinite Set — Narration Script & Segment Manifest

Video: `lc2336_smallest_number_voiceover.mp4` (99.0s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 197 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB (measured −16.1 LUFS, true peak −1.43 dBTP).
Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.2 | 6.04 | Title / hook | Smallest Number in Infinite Set. Pop the smallest present number, and sometimes add one back. |
| 02 | 6.5 | 6.02 | Example: pop 1, pop 2, addBack 2, pop 2 | Pop gives one, pop gives two. Add back two, and the next pop returns two again instead of three. |
| 03 | 12.8 | 6.63 | Intuition: cur pointer + heap + set | Track fresh numbers with a current pointer. Recycled numbers wait in a min-heap, and a set prevents duplicates. |
| 04 | 19.7 | 5.85 | Mechanism: fresh pops 1, 2 | The heap is empty, so pops come from the pointer: one, then two. The pointer advances to three. |
| 05 | 26.3 | 5.55 | Mechanism: addBack 2, pop 2, addBack 1 | Add back two, and it enters the heap. The next pop takes two from the heap. Then one is added back. |
| 06 | 37.6 | 7.08 | Mechanism: duplicate/never-removed ignored, pop 1, pop 3 | Adding one again is ignored, and seven is ignored because it was never removed. Pops now give one, then the fresh three. |
| 07 | 57.3 | 7.08 | Edge cases: addBack no-ops | Add back does nothing for a number already waiting, or for one at or beyond the pointer, because those are already present. |
| 08 | 67.4 | 6.17 | Code: popSmallest heap first | Pop smallest first checks the heap. If a recycled number waits there, remove it from the set and return it. |
| 09 | 76.1 | 7.17 | Code: pointer fallback and addBack guard | Otherwise return the pointer and advance it. Add back only pushes numbers below the pointer that are not already waiting. |
| 10 | 84.6 | 8.02 | Complexity / recap | Heap operations cost log m for m recycled numbers, while fresh pops are constant time. Extra space is big O of m. |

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
