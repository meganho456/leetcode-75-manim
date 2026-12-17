# 206. Reverse Linked List — Narration Script & Segment Manifest

Video: `lc206_reverse_linked_list_voiceover.mp4` (112.4s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 207 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 4.4 | Title / hook | Reverse Linked List. Every arrow turns around; the tail becomes the head. |
| 02 | 5.8 | 7.9 | Example + the catch | One, two, three, four, five becomes five, four, three, two, one. Flip an arrow too early, though, and the rest of the list is lost. |
| 03 | 16.2 | 7.1 | Intuition: prev / curr / next | Three pointers protect us. Prev starts as null, curr is node one, and next saves node two before anything flips. |
| 04 | 24.8 | 8.3 | Flip 1 and 2, pointers step | Flip node one back to null. Step: prev to one, curr to two, next saves three. Flip node two back to one. Save, flip, step. |
| 05 | 37.1 | 7.6 | Flip 3 and 4, pointers step | Node three flips back to two. Step, then node four flips back to three. Now prev is four, curr is five, next is null. |
| 06 | 49.5 | 6.8 | Last flip, prev is the new head | Last flip: five points back to four. Curr falls to null, the loop stops, and prev, node five, is the new head. |
| 07 | 66.7 | 6.5 | Edge cases: empty, single node | Empty list: curr starts null, so null returns at once. Single node: flip to null, return it as head. |
| 08 | 80.7 | 6.7 | Code: save nxt before the flip | In code, prev is None, curr is head. Save nxt before the flip; that line protects the rest of the list. |
| 09 | 90.7 | 6.8 | Code: flip, step, return prev | Flip curr next to prev, then step both: prev takes curr, curr takes nxt. When curr is null, prev is head. |
| 10 | 99.4 | 6.0 | Complexity / recap | Each node visited once: big O of n time, big O of one space. Save next, flip, step. |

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
