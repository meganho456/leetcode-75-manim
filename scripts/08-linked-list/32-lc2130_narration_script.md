# 2130. Maximum Twin Sum of a Linked List — Narration Script & Segment Manifest

Video: `lc2130_maximum_twin_sum_voiceover.mp4` (109.0s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 213 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 5.7 | Title / hook | Maximum Twin Sum. First pairs with last, second with second last. Which sum is biggest? |
| 02 | 6.4 | 8.3 | Example sums + no index from end | Three plus five is eight, seven plus two is nine, four plus six is ten. Answer: ten. But a list has no index from the end. |
| 03 | 16.4 | 7.1 | Intuition: slow/fast find the middle | So fold it in half. First, find the middle: slow and fast start at head; fast moves two nodes per step, slow one. |
| 04 | 25.0 | 8.2 | Slow/fast steps to the second half | Slow to seven, fast hops to four. Slow to four, fast to two. Slow lands on six as fast falls off: six starts half two. |
| 05 | 37.7 | 9.8 | Reverse second half (mutation note) | Reverse the second half in place. Five, two, six faces three, seven, four: twins in columns. Note, this mutates the list; re-reverse to restore. |
| 06 | 47.8 | 8.8 | Twin columns, sums, maximum | Walk both halves: three plus five, eight. Seven plus two, nine. Four plus six, ten. Maximum twin sum: ten, the innermost pair. |
| 07 | 62.9 | 6.8 | Edge cases: two nodes, max not first | Two nodes: one pair, nine plus four is thirteen. And check every pair; the maximum can hide in a later column. |
| 08 | 77.5 | 6.7 | Code: middle + reverse phases | Code, three phases: slow and fast find the middle, then reverse the second half with prev and curr pointers. |
| 09 | 87.3 | 6.1 | Code: scan; stack alternative costs O(n) | Walk left and right together, tracking the best sum. A stack works too, but costs big O of n space. |
| 10 | 96.0 | 6.1 | Complexity / recap | Three linear passes: big O of n time, constant extra space. Fold the list; the twins line up. |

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
