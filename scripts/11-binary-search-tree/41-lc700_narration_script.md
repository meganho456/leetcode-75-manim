# 700. Search in a Binary Search Tree — Narration Script & Segment Manifest

Video: `lc700_search_in_bst_voiceover.mp4` (106.2s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 225 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS (measured -16.09 LUFS, true peak -1.33 dB).
Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 4.2 | Title / hook | Search in a Binary Search Tree. One comparison throws away half the tree. |
| 02 | 6.2 | 5.0 | Example: search 15 | Return the node with the target value, plus everything under it. We search for fifteen. |
| 03 | 12.8 | 7.2 | BST property shading | The key is the B S T property. At every node, the whole left subtree is smaller, and the whole right subtree is bigger. |
| 04 | 23.8 | 7.8 | Compare at 20, discard right | Curr starts at the root, twenty. Fifteen is smaller, so we go left, and the entire right half is discarded without a single look. |
| 05 | 33.0 | 7.4 | Compare at 10, discard 5 | At ten, fifteen is bigger, so we go right. Node five is discarded too. Every step throws away half of what is left. |
| 06 | 41.5 | 8.0 | Found: return subtree | Fifteen equals fifteen: found. We return that node as is, and thirteen and seventeen come along for free. No copying at all. |
| 07 | 50.5 | 9.2 | Edge: absent 16, root match | If the value is absent, curr eventually falls off the tree to null, and null is the answer. If the root matches, we return everything in one step. |
| 08 | 69.8 | 6.2 | Code: loop and return | In code, curr starts at the root and loops while it exists. Equal means return curr, subtree and all. |
| 09 | 80.2 | 6.4 | Code: step left/right | Otherwise, one line steps left when the target is smaller, and right when it is bigger. The loop only ends at null. |
| 10 | 89.5 | 12.2 | Complexity O(h)/O(1), skewed | Time is big O of h, the height, and the iterative loop uses big O of one extra space. But a skewed tree has height n, and the advantage vanishes. Compare, discard half, step down. |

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
set up or used. Synthetic-voice disclosure should accompany any published video.

## Notes

- Keep this manifest with the video: it is the single source of truth for
  what is said, when, and which file replaces which segment.
- Sync is beat-level: a segment may start a second or so before or after
  the exact visual it describes; on-screen captions carry the exact beat.
- Problem statement is paraphrased in our own words; examples and code are
  our own.
- Review-before-publish only: nothing has been uploaded or published.
