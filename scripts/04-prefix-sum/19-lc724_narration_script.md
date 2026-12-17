# 724. Find Pivot Index — Narration Script & Segment Manifest

Video: `lc724_find_pivot_index_voiceover.mp4` (99.4s, 1920×1080@30)
Narration: **generic synthetic English voice (Kokoro `af_heart`)** — not Megan's
voice, not a clone or imitation of anyone. Script: 10 segments, written to be
spoken (numbers spelled as they sound). Review-before-publish only — nothing
has been uploaded or published.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.6 | 4.2 | Title / hook | Find Pivot Index: where the left sum exactly equals the right sum. |
| 02 | 6.0 | 4.5 | Example | Three, one, two, four, two, four. Index three balances, six against six. |
| 03 | 16.4 | 4.0 | Intuition: balance scale | Try each index as the pivot, and compare the sums on both sides. |
| 04 | 24.2 | 4.4 | Intuition: total trick | Never re-sum the right: it is total minus left minus the pivot itself. |
| 05 | 31.5 | 4.2 | Main sweep start | The total is sixteen. Start at index zero, with a left sum of zero. |
| 06 | 40.3 | 3.1 | Main sweep: fold into left | Each step, the old pivot folds into the running left sum. |
| 07 | 49.2 | 3.6 | Main result | At index three, left and right are both six. Return three. |
| 08 | 54.1 | 4.5 | Edge: pivot at 0 / none | The pivot can be index zero; and if nothing balances, return minus one. |
| 09 | 67.0 | 5.4 | Code | In code: sum once, sweep once, and test left against total minus left minus x. |
| 10 | 84.3 | 4.8 | Complexity / recap | Linear time, constant extra space. Balance both sides with the total trick. |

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
render (`manim -qh --frame_rate 30 lc724_find_pivot_index.py FindPivotIndexVideo`) — no re-render needed.

## Notes

- Example: `nums = [3, 1, 2, 4, 2, 4]` (total 16) → return `3` (left 3+1+2=6, right 2+4=6).
- Edge cases shown: `[0, 2, -2]` → `0` (empty left side), `[1, 2, 3]` → `-1` (never balances).
- O(n) time (one sum + one sweep), O(1) extra space.
- Unit tests run before rendering (all pass): `[3,1,2,4,2,4]` → 3; `[0,2,-2]` → 0; `[1,2,3]` → -1; `[2,1,-1]` → 0; `[1,-1,0]` → 2; `[0]` → 0.
