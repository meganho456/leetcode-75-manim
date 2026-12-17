# 872. Leaf-Similar Trees — Narration Script & Segment Manifest

Video: `lc872_leaf_similar_trees_voiceover.mp4` (111.8s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 204 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.9 | Title / hook | Leaf-Similar Trees. Two trees can have completely different shapes, yet still carry the same leaves in the same order. |
| 02 | 7.6 | 7.2 | Example: different shapes, same leaves | Tree A is bushy and tree B leans to the right, but both read two, five, seven, fourteen, sixteen from the left. |
| 03 | 15.4 | 7.3 | Intuition: leaf definition, left before right | A leaf is a node with no children. Walk depth-first, always finishing the left subtree before the right, and collect leaves. |
| 04 | 23.1 | 6.3 | Walk tree A, collect leaves | Walking tree A, the pointer dives left first. Each leaf it meets drops into the sequence in visit order. |
| 05 | 38.0 | 6.8 | Walk tree B, collect leaves | Now the same walk on tree B. The leaning shape changes the route, but the leaves arrive in the identical order. |
| 06 | 53.0 | 7.2 | Compare lists, true | Compare the two lists position by position. Every pair matches, so the trees are leaf-similar and the answer is true. |
| 07 | 61.1 | 6.7 | Edge cases: single node, early mismatch | A single node is its own leaf. But one mismatched position, like nine against seven, makes the answer false. |
| 08 | 76.7 | 7.1 | Code: leaf helper, order | The helper appends a node's value only when both children are missing, then recurses left before right to preserve order. |
| 09 | 89.3 | 6.7 | Code: compare lists | Fill one list from each tree, then return whether the lists are equal. That checks values, order, and length together. |
| 10 | 98.0 | 6.8 | Complexity / recap | Each node is visited once, so time is big O of n plus m. Space is the stack height plus the leaf lists. |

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
