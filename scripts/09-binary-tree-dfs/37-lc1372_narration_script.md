# 1372. Longest ZigZag Path in a Binary Tree — Narration Script & Segment Manifest

Video: `lc1372_longest_zigzag_path_voiceover.mp4` (118.4s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it. Synthetic-voice disclosure
should accompany any published video.
Script: 249 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to
-16.09 LUFS with true peak -1.28 dB. Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.2 | Title / hook | Longest ZigZag Path in a Binary Tree. Left, right, left, right: how long can the zigzag run? |
| 02 | 8.0 | 8.4 | Example: best path, edges not nodes | Here the best run goes right, left, right, left, starting at node two, not the root. Five nodes, but the answer is four, because it counts edges. |
| 03 | 17.9 | 9.9 | Intuition: direction + streak state | Depth-first search carries two things down: the direction we just took, and the current streak. Alternate and the streak grows; repeat a direction and it restarts at one. |
| 04 | 29.5 | 10.9 | Right, then right again: restart | Root to node two is a right move: streak one. Right again to node five: same direction, so the streak restarts at one. That restart is why the best path starts below the root. |
| 05 | 41.1 | 6.6 | Left, right: streak builds | Now left to node eight: alternating, streak two. Right to node ten: streak three. The zigzag is building. |
| 06 | 52.8 | 6.5 | Streak four; other branches; best highlighted | Left to node eleven: streak four, the answer. Every other branch is explored too, and none of them beats four. |
| 07 | 68.8 | 8.3 | Edge cases: single node, straight chain | Edge cases. A single node has no edges, so the answer is zero. A straight chain repeats one direction, so it never beats one. |
| 08 | 80.1 | 8.6 | Code: dfs state, best update | In code, the helper takes the node, the direction we arrived from, and the streak. At every node, the streak competes for the best answer so far. |
| 09 | 91.2 | 9.1 | Code: extend vs restart, root start | Same direction restarts at one; the opposite direction adds one, and the other branch mirrors it. Start at the root with no direction and a streak of zero. |
| 10 | 101.1 | 8.7 | Complexity / recap | One pass over every node: big O of n time, and big O of h space for the recursion stack. Alternate to extend; repeat to restart. |

Audio for each segment is in `narration_segments_kokoro/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced final was
made by delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, true-peak ceiling −1.5 dB), padding the tail with silence,
and copying the rendered video stream unchanged (AAC 160k audio).

## Regenerating narration later

The numbered segments and this manifest are kept so the narration can be
regenerated with the same (or another) synthetic voice engine if needed:
synthesize each segment above as its own file named `01`, `02`, … `10`,
aiming roughly for the durations above (±1 second is fine), then
loudness-normalize, place each at its start time, and re-mux onto the same
video — the picture does not need to be re-rendered. No voice cloning is
set up or used.

## Notes

- Keep this manifest with the video: it is the single source of truth for
  what is said, when, and which file replaces which segment.
- Sync is beat-level: a segment may start a second or so before or after
  the exact visual it describes; on-screen captions carry the exact beat.
  Segments do not overlap each other.
- Problem statement is paraphrased in our own words; examples and code are
  our own.
- Review-before-publish only: nothing has been uploaded or published.
