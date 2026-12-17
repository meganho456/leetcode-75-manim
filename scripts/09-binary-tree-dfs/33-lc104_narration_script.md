# 104. Maximum Depth of Binary Tree — Narration Script & Segment Manifest

Video: `lc104_maximum_depth_of_binary_tree_voiceover.mp4` (124.6s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 198 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 5.9 | Title / hook | Maximum Depth of Binary Tree. How many nodes sit on the longest path from the root down to a leaf? |
| 02 | 6.6 | 5.7 | Example: depth 4 via 4-2-3-6 | In this tree, the deepest route runs four, two, three, six. That is four nodes, so the depth is four. |
| 03 | 17.5 | 6.6 | Intuition: 1 + deeper child | The idea is recursive. A node's depth is one, for itself, plus the deeper of its two children's depths. |
| 04 | 27.7 | 5.6 | Dive left, stack grows | We dive down the left side first. Each call waits on the stack while its child explores below it. |
| 05 | 38.8 | 5.8 | Returns bubble up left subtree | Leaves return one, and the answers bubble up: node three returns two, then node two returns three. |
| 06 | 55.3 | 5.7 | Right subtree, root answer | The right side only reaches two, so the root takes the deeper side: one plus three equals four. |
| 07 | 74.2 | 6.8 | Edge cases: empty, single, skewed | Edge cases: an empty tree is zero, a single node is one, and a skewed chain is as deep as it is long. |
| 08 | 90.0 | 6.8 | Code: base case and two recursive calls | In code, the base case returns zero for an empty node. Otherwise, recurse into the left and right children. |
| 09 | 102.3 | 6.5 | Code: return 1 + max | Then return one plus the maximum of the two sides. That single line adds yourself above the best path below. |
| 10 | 110.8 | 6.6 | Complexity / recap | Every node is visited once: big O of n time. The stack grows with the height, so space is big O of h. |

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
