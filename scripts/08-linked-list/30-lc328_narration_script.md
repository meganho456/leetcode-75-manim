# 328. Odd Even Linked List — Narration Script & Segment Manifest

Video: `lc328_odd_even_linked_list_voiceover.mp4` (106.1s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 223 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 4.0 | Title / hook | Odd Even Linked List. Odd positions first, then even positions. |
| 02 | 6.8 | 9.2 | Example + rule | One, two, three, four, five, six becomes one, three, five, then two, four, six. Position decides, not the value, and each group keeps its order. |
| 03 | 16.8 | 8.1 | Intuition: two chains, save even_head | Picture two chains in one list. Odd starts at node one, even at node two. Save even head: we need node two again at the end. |
| 04 | 28.5 | 8.9 | First jumps: odd->3, even->4 | Rewire: odd next skips node two, landing on three. Even next skips node three, landing on four. Both pointers step to their new tails. |
| 05 | 40.3 | 8.1 | Second jumps: odd->5, even->6 | Repeat: odd next jumps three to five, even next jumps four to six, which points to null. Even is out of nodes, so the loop stops. |
| 06 | 51.6 | 8.4 | Chains separate, stitch, merged result | Now two chains: odds one, three, five; evens two, four, six. One stitch joins them: the odd tail points to even head. Done. |
| 07 | 66.4 | 7.6 | Edge cases: one node, two nodes | Edge cases: one node is already grouped, since even starts as null. Two nodes are already in order, and the stitch changes nothing. |
| 08 | 78.7 | 8.3 | Code: save even_head, jump loop | In code, save even head first. Each round, odd jumps over an even node, then even jumps over an odd node. Both pointers step. |
| 09 | 87.4 | 7.8 | Code: order matters, stitch, return | Rewire odd first, because even's jump reads the new odd next. Finally stitch the odd tail to even head, and return head. |
| 10 | 95.6 | 6.7 | Complexity / recap | One pass: big O of n time, big O of one extra space. Split by position, then stitch the chains. |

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
