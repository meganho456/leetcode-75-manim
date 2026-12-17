# 1207. Unique Number of Occurrences — Narration Script & Segment Manifest

Video: `lc1207_unique_number_of_occurrences_voiceover.mp4` (93.9s, 1920×1080@30)
Narration: **generic synthetic English voice (Kokoro `af_heart`)** — not Megan's
voice, not a clone or imitation of anyone. Script: 10 segments, written to be
spoken (numbers spelled as they sound). Review-before-publish only — nothing
has been uploaded or published.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.6 | 4.1 | Title / hook | Unique Number of Occurrences: do any two values appear equally often? |
| 02 | 6.0 | 4.2 | Example | Five once, eight twice, three three times. All counts differ, so true. |
| 03 | 16.4 | 3.9 | Intuition: group and count | First group equal values together, and count how big each group is. |
| 04 | 23.8 | 3.9 | Intuition: check the counts | Then forget the values. The real question is whether the counts repeat. |
| 05 | 31.1 | 3.6 | Main: frequency bars | Sweep once, tallying each value into its own frequency bar. |
| 06 | 41.7 | 3.6 | Main: set of counts | Drop the counts, one, two, three, into a set and compare sizes. |
| 07 | 45.5 | 4.1 | Main result | Three counts go in, three remain. Nothing collapsed, so return true. |
| 08 | 50.5 | 4.0 | Edge: shared count → false | But if two values share a count, the set shrinks, and the answer is false. |
| 09 | 65.1 | 3.8 | Code | Counter tallies the values; then compare the counts list with its set. |
| 10 | 78.7 | 4.9 | Complexity / recap | Linear time, space for the distinct values. Check the counts, not just the values. |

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
render (`manim -qh --frame_rate 30 lc1207_unique_number_of_occurrences.py UniqueOccurrencesVideo`) — no re-render needed.

## Notes

- Example: `arr = [5, 8, 8, 3, 3, 3]` → counts 1, 2, 3, all different → `true`.
- Edge case shown: `[1, 1, 2, 2]` → counts [2, 2], set of counts shrinks → `false`.
- O(n) time (one counting pass), O(n) space (one entry per distinct value).
- Unit tests run before rendering (all pass): `[5,8,8,3,3,3]` → true; `[1,1,2,2]` → false; `[1]` → true; `[1,2]` → false; `[-3,0,1,-3,1,1,1,-3,10,0]` → true.
