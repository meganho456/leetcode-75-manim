# 236. Lowest Common Ancestor of a Binary Tree — Narration Script & Segment Manifest

Video: `lc236_lowest_common_ancestor_voiceover.mp4` (118.7s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it. Synthetic-voice disclosure
should accompany any published video.
Script: 269 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to
-16.07 LUFS with true peak -1.33 dB. Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.6 | Title / hook | Lowest Common Ancestor of a Binary Tree. Two targets, one tree: where do their paths to the root first meet? |
| 02 | 8.4 | 8.1 | Example: p=1, q=7 meet at node 3 | Targets one and seven: their paths upward first meet at node three. Node eight is also a common ancestor, but not the lowest one. |
| 03 | 18.1 | 9.0 | Intuition: ask each subtree | Recursion asks every subtree one question: is a target hiding down there? A subtree answers with the target it found, or None if it found nothing. |
| 04 | 28.6 | 8.2 | Targets report up; None from empty side | Node one is target p, so it reports itself upward. Node four reports None. Node seven is target q, so it reports seven. |
| 05 | 38.7 | 8.3 | Node 6 passes 7 up; right side None | Node six heard only from its right side, so it passes seven further up. The whole right side of the root finds nothing: None bubbles up. |
| 06 | 49.1 | 11.1 | Both sides report at node 3: LCA | At node three, the left reports one and the right reports seven. Both sides found a target, so node three itself is the lowest common ancestor. The root just passes it up. |
| 07 | 64.0 | 12.2 | Edge cases: ancestor target, same subtree | Edge case: if p is three and q is seven, three is itself the answer, because a node counts as its own ancestor here. Both targets on one side is fine too; the empty side returns None. |
| 08 | 77.9 | 10.4 | Code: base case handles ancestor | Six lines of recursion. Base case first: an empty subtree, or a node that is itself a target, returns itself. That one line handles the ancestor case. |
| 09 | 89.8 | 10.2 | Code: both report = split point | Ask both children. If both report back, this node is the split point: the lowest common ancestor. Otherwise, pass up whichever side found something, or None. |
| 10 | 101.5 | 9.0 | Complexity / recap | One pass over every node: big O of n time, and big O of h space for the recursion stack. Both sides report? This node is the answer. |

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
