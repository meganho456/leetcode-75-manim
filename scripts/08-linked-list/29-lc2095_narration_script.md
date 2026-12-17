# 2095. Delete the Middle Node of a Linked List — Narration Script & Segment Manifest

Video: `lc2095_delete_the_middle_node_voiceover.mp4` (96.5s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 205 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB (measured values in the batch
review notes). Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.3 | 6.0 | Title / hook | Delete the Middle Node of a Linked List. Remove the middle in a single pass, without counting the length first. |
| 02 | 6.9 | 6.6 | Example 1-2-3-4-5 -> 1-2-4-5 | One, two, three, four, five: the middle is three. Splice it out and the list becomes one, two, four, five. |
| 03 | 16.9 | 6.3 | Intuition: dummy, slow, fast | Use slow and fast pointers, plus a dummy node before the head so that prev always has somewhere to stand. |
| 04 | 25.4 | 7.0 | Step 1: fast jumps two | Each step, prev trails slow, slow moves one node, and fast jumps two. Fast covers ground twice as quickly. |
| 05 | 32.5 | 7.1 | Step 2: slow on middle | After two steps, fast sits on five and cannot jump again. That means slow is exactly on the middle node, three. |
| 06 | 40.1 | 6.6 | Rewire prev.next around middle | Rewire one arrow: prev dot next skips slow and points straight to four. Node three is unlinked from the list. |
| 07 | 50.0 | 7.1 | Edge: single node / even length | Edge cases: a single node deletes to an empty list. With even length, slow stops on the second of the two middles. |
| 08 | 64.0 | 7.0 | Code: setup | In code, set up the dummy, prev, slow, and fast. The loop runs while fast and fast dot next both exist. |
| 09 | 74.0 | 8.1 | Code: loop + rewire | Inside, prev follows slow and fast jumps two. Afterwards, one rewiring line skips the middle; return dummy dot next. |
| 10 | 82.5 | 7.5 | Complexity / recap | One pass is big O of n time, with big O of one extra space. Fast finds the middle; prev rewires around it. |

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
- Problem wording and examples are paraphrased/original.
- Review-before-publish only: nothing has been uploaded or published.
