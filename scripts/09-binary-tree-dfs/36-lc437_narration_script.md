# 437. Path Sum III — Narration Script & Segment Manifest

Video: `lc437_path_sum_iii_voiceover.mp4` (108.6s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 208 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to
−16.04 LUFS with true peak −1.47 dB. Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 5.63 | Title / hook | Path Sum Three. Count downward paths that add up to the target. They can start and end anywhere. |
| 02 | 6.15 | 7.10 | Example + negatives | Our target is six. Negative values are allowed, so a path can overshoot and still come back. Four paths will match. |
| 03 | 13.33 | 8.04 | Intuition: prefix sums + map | Track prefix sums from the root. If an earlier prefix equals the current prefix minus target, the path between them sums to target. |
| 04 | 22.47 | 8.06 | Left branch, first path | Start with zero seen once. Five, then eight, then minus two brings the prefix to six. We need zero, found once: first path. |
| 05 | 39.97 | 7.04 | Backtrack removes prefix, second path | Backtrack and remove six from the map. The other three makes prefix eleven; we need five, found once. Second path. |
| 06 | 47.43 | 7.21 | Right branch, prefix reuse, total | On the right, prefix six appears again, cleanly, because backtracking removed the old one. Two more paths: four in total. |
| 07 | 64.9 | 6.66 | Edge cases | No matching prefix means no path. Paths need not start at the root, and negatives mean we can never prune early. |
| 08 | 77.1 | 6.31 | Code: look back | In code, add the node to the prefix, then count how often prefix minus target has been seen on this path. |
| 09 | 86.9 | 6.95 | Code: backtrack removal | Record the prefix, recurse into both children, then decrement it on the way out. That removal keeps branches separate. |
| 10 | 95.4 | 6.93 | Complexity / recap | Each node visited once: big O of n time and big O of n space for the map. Prefix, look back, backtrack. |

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
