# 199. Binary Tree Right Side View — Narration Script & Segment Manifest

Video: `lc199_right_side_view_voiceover.mp4` (1920×1080@30; exact duration
in the batch REVIEW.md)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 214 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.3 | 5.4 | Title / hook | Binary Tree Right Side View. Stand on the right of the tree: which nodes can you actually see? |
| 02 | 5.9 | 6.5 | Example + the left-node puzzle | From the right, nodes hide behind the rightmost node on their level. Our tree shows four, seven, nine, and eight. |
| 03 | 16.3 | 6.7 | Intuition: BFS, last per level | Breadth-first search visits level by level. On each level, only the last node visited is visible from the right. |
| 04 | 23.2 | 8.1 | Levels 1–2 | Level one is just the root, four, so four goes into the answer. Level two is two, then seven: seven is last, so seven joins. |
| 05 | 39.0 | 6.1 | Level 3 | Level three runs one, three, six, nine. Nine is last on the level, so nine is the visible node. |
| 06 | 50.5 | 7.0 | Level 4: left-only node visible | Level four has a single node, eight, hanging on the left. Nothing blocks it, so a left-side node can still be seen. |
| 07 | 65.2 | 8.0 | Edge cases | Edge cases: an empty tree gives an empty list. One node gives itself. A left-skewed chain shows every node, one per level. |
| 08 | 79.1 | 6.7 | Code: snapshot level size | In code, a queue holds the current level. Snapshot its size first, so children pushed now wait for the next round. |
| 09 | 89.3 | 7.7 | Code: last index appends | Pop each node in order. When the index hits size minus one, that node is last, so append its value, then queue its children. |
| 10 | 98.4 | 7.7 | Complexity / recap | Every node is queued once: big O of n time, big O of w space for the widest level. Last node per level wins. |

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
  Segments 04–07 finish several seconds before the next beat while the
  level animation plays out under captions.
- Problem statement is paraphrased in our own words; examples and code are
  our own.
- Review-before-publish only: nothing has been uploaded or published.
