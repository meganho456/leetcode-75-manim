# 994. Rotting Oranges — Narration Script & Segment Manifest

Video: `lc994_rotting_oranges_voiceover.mp4` (129.2s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it. Synthetic-voice disclosure
should accompany any published video.
Script: 187 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 8.5 | Title / hook | Rotting Oranges. Every minute, rot spreads to fresh oranges directly above, below, left, or right. How long until none are fresh? |
| 02 | 9.6 | 6.9 | Example: 2 rotten, 13 fresh, 5 minutes | This crate starts with two rotten oranges and thirteen fresh ones. The last fresh orange rots after five minutes. |
| 03 | 24.8 | 7.2 | Intuition: multi-source BFS | Use multi source breadth first search. Put every rotten orange in the queue first, so all of them spread simultaneously. |
| 04 | 36.3 | 5.8 | Minute 1 ring, fresh count down | Minute one rots five neighbors of the two sources. We count fresh oranges down as each one turns. |
| 05 | 45.0 | 5.5 | Minutes 2-4 rings | Minutes two and three push the rings outward. A whole queue level is one minute, never one orange. |
| 06 | 58.1 | 5.2 | Minute 5: fresh = 0, return 5 | By minute five the final corner rots and fresh reaches zero, so the answer is five. |
| 07 | 68.5 | 7.4 | Edge: unreachable = -1; no fresh = 0 | If fresh oranges remain when the queue empties, they are unreachable: return minus one. No fresh at all means zero. |
| 08 | 88.1 | 5.0 | Code: scan sources + fresh | In code, first scan the grid: enqueue every rotten orange and count every fresh one. |
| 09 | 98.9 | 6.0 | Code: level = one minute | Then process the queue one level at a time, rotting fresh neighbors, and add one minute after each level. |
| 10 | 113.4 | 6.9 | Complexity / recap | Each cell changes state at most once: big O of rows times columns time, and queue space of the same order. |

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
set up or used.

## Notes

- Keep this manifest with the video: it is the single source of truth for
  what is said, when, and which file replaces which segment.
- Sync is beat-level: a segment may start a second or so before or after
  the exact visual it describes; on-screen captions carry the exact beat.
- Problem statement is paraphrased in our own words; examples and code are
  our own.
- Review-before-publish only: nothing has been uploaded or published.
