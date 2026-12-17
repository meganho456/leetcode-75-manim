# 450. Delete Node in a BST — Narration Script & Segment Manifest

Video: `lc450_delete_node_in_bst_voiceover.mp4` (142.8s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 265 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS (measured -16.11 LUFS, true peak -1.18 dB).
Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 5.2 | Title / hook | Delete Node in a B S T. Removing a node is easy. Keeping the order is the puzzle. |
| 02 | 6.4 | 6.3 | Example: delete root 20 | Delete the key and return the new root. Our example deletes twenty, the root itself, keeping in-order sorted. |
| 03 | 13.4 | 8.8 | BST property + search for 5 | First, find it, using the B S T property: left is smaller, right is bigger. To delete five, go left at twenty, then left again at ten. |
| 04 | 30.3 | 7.1 | Case 1: leaf snip | Case one: a leaf. Five has no children, so just snip it off. Its parent now points to null, and nothing else moves. |
| 05 | 40.1 | 10.3 | Case 2: one-child splice | Case two: one child. Thirty has only thirty-five, so splice thirty out and let thirty-five slide up into its place. Still bigger than twenty, so still valid. |
| 06 | 56.6 | 10.3 | Case 3: successor idea + walk | Case three is the hard one: two children. Neither child can simply slide up, so we borrow a value instead: the successor, the smallest value in the right subtree. |
| 07 | 76.3 | 8.8 | Case 3: copy + delete successor | Walk left from thirty to twenty-five, copy twenty-five into the root, then delete the original twenty-five, which is now an easy leaf deletion. |
| 08 | 91.7 | 12.1 | Edges: absent/root/direct succ | Deleting an absent key changes nothing. Deleting the root is fine, as long as the caller uses the returned root. And if the right child has no left child, it is the successor immediately. |
| 09 | 104.5 | 11.1 | Code: recursion, three cases | In code, recurse toward the key and reattach each child. Missing a child means return the other one. Two children means copy the successor, then delete it. Always return root. |
| 10 | 126.2 | 13.8 | Complexity O(h), skewed, recap | Time is big O of h for the search and the successor walk, and recursion uses big O of h space. A skewed tree makes h equal n. Leaf: snip. One child: splice. Two: successor copy. |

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
