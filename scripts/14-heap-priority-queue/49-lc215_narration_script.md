# 215. Kth Largest Element in an Array — Narration Script & Segment Manifest

Video: `lc215_kth_largest_voiceover.mp4` (96.4s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 201 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB (measured −16.1 LUFS, true peak −1.36 dBTP).
Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.3 | 5.74 | Title / hook | Kth Largest Element in an Array. Find the value that sits k-th from the top. |
| 02 | 6.5 | 8.11 | Example: [7,2,9,4,9,5], k=3, answer 7 | Take seven, two, nine, four, nine, five, with k equals three. Sorted downward, the third value is seven, and both nines count. |
| 03 | 15.7 | 4.91 | Intuition: min-heap of k largest, root is answer | Keep only the k largest in a min-heap. Its root is the kth largest. |
| 04 | 21.9 | 6.40 | Mechanism: push 7, 2, 9 — heap fills | Feed in seven, two, and nine. The heap fills to size three, and its root is two, the smallest of the three. |
| 05 | 35.5 | 7.83 | Mechanism: 4 evicts 2, second 9 evicts 4 | Four arrives, so two is evicted. Then the second nine arrives, and four is evicted. The heap now holds seven, nine, nine. |
| 06 | 44.7 | 6.68 | Mechanism: 5 evicts itself, root 7 | Five is too small: it enters and is immediately evicted. The root stays seven, so the answer is seven. |
| 07 | 54.6 | 8.23 | Edge cases: k=1, k=n, duplicates | If k is one, the heap keeps just the maximum. If k equals n, the root is the minimum. Duplicates occupy separate slots. |
| 08 | 64.7 | 6.38 | Code: push all, pop overflow | In code, push every value onto the heap. Whenever the size exceeds k, pop the smallest value back out. |
| 09 | 73.4 | 6.02 | Code: return heap[0] | After the loop, heap index zero is the root. That root is the kth largest, so return it. |
| 10 | 81.9 | 8.53 | Complexity / recap | Each of n values costs log k, giving n log k time. The heap stores at most k values, so extra space is big O of k. |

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
