# 2215. Find the Difference of Two Arrays — Narration Script & Segment Manifest

Video: `lc2215_find_the_difference_of_two_arrays_voiceover.mp4` (94.2s, 1920×1080@30)
Narration: **generic synthetic English voice (Kokoro `af_heart`)** — not Megan's
voice, not a clone or imitation of anyone. Script: 10 segments, written to be
spoken (numbers spelled as they sound). Review-before-publish only — nothing
has been uploaded or published.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.6 | 3.8 | Title / hook | Difference of Two Arrays: what each array has that the other one lacks. |
| 02 | 6.0 | 4.9 | Example | Four, two, seven, two, nine, against seven, three, four, three, gives two-nine, and three. |
| 03 | 16.4 | 3.6 | Intuition: think sets | Duplicates and order do not matter here. Think sets, not lists. |
| 04 | 23.5 | 3.6 | Intuition: the two sets | As sets, that is four, two, seven, nine, and seven, three, four. |
| 05 | 30.5 | 3.3 | Main: shared values cancel | Four and seven live in both sets, so watch them cancel out. |
| 06 | 37.5 | 3.2 | Main: leftovers remain | What remains is two and nine on the left, three on the right. |
| 07 | 45.2 | 3.0 | Main result | Collect the leftovers: return two-nine, and three. |
| 08 | 50.1 | 3.7 | Edge: identical arrays | Identical arrays cancel completely, leaving two empty lists. |
| 09 | 61.8 | 3.8 | Code | Build both sets, subtract each way, and return the two differences. |
| 10 | 79.0 | 5.1 | Complexity / recap | Linear time and space in the distinct values. Cancel the shared, keep the leftovers. |

Audio for each segment is in `narration_segments_kokoro/` as `01.mp3` … `10.mp3`,
matching the numbers above (Kokoro `af_heart`, speed 1.0, en-us). The voiced
video was made by delaying each segment to its start time, mixing,
loudness-normalizing (two-pass loudnorm, −16 LUFS target; measured
-16.1 LUFS integrated, true peak -1.5 dB,
max volume -1.5 dB — no clipping), and copying the silent video stream
unchanged (AAC 160k audio).

## Regenerating narration later

The numbered segments + this manifest are the source of truth: re-synthesize
each segment's exact text with any engine/voice, place it at its start time
(nudging if pace differs), loudness-normalize, and re-mux onto the same silent
render (`manim -qh --frame_rate 30 lc2215_find_the_difference_of_two_arrays.py DifferenceOfTwoArraysVideo`) — no re-render needed.

## Notes

- Example: `nums1 = [4, 2, 7, 2, 9]`, `nums2 = [7, 3, 4, 3]` → `[[2, 9], [3]]` (duplicates in both arrays collapse in the sets; order inside each list is free).
- Edge case shown: `[5, 5, 8]` vs `[8, 5, 5]` → `[[], []]`.
- O(n + m) time and O(n + m) space for the two sets.
- Unit tests run before rendering (all pass, compared as sets): main example → {2,9}/{3}; `[5,5,8]`/`[8,5,5]` → empty/empty; `[1,2]`/`[3,4]` → {1,2}/{3,4}; `[1,1,1]`/`[1]` → empty/empty; `[]`/`[9]` → empty/{9}.
