# 1926. Nearest Exit from Entrance in Maze — Narration Script & Segment Manifest

Video: `lc1926_nearest_exit_voiceover.mp4` (127.1s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it. Synthetic-voice disclosure
should accompany any published video.
Script: 196 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.5 | Title / hook | Nearest Exit from Entrance in Maze. Starting inside, what is the fewest steps to reach any cell on the border? |
| 02 | 7.9 | 6.9 | Example: answer 5, top exit 8 | Walls block movement. Here the closest border opening is five steps away, even though another exit is farther. |
| 03 | 21.5 | 7.1 | Intuition: BFS layers = distance | Breadth first search expands in layers. Every cell in one layer is exactly one step farther than the layer before. |
| 04 | 33.2 | 7.2 | Layers 0-1, visited on enqueue | Layer zero is the entrance. Its open neighbors form layer one, and we mark them visited so nobody enters twice. |
| 05 | 42.6 | 6.3 | Layers 2-4 snake down | Layers two and three snake downward. Because we never jump ahead, the first border cell we reach must be nearest. |
| 06 | 55.8 | 6.0 | Layer 5: border exit, return 5 | At layer five we step onto the bottom border. That is an exit, so we return five and stop searching. |
| 07 | 66.3 | 6.7 | Edge: entrance not exit; sealed = -1 | The entrance never counts, even on the border. And if the queue empties with no exit found, return minus one. |
| 08 | 85.6 | 5.4 | Code: seed queue + visited | In code, seed a queue with the entrance and distance zero, and remember every visited cell. |
| 09 | 101.2 | 7.1 | Code: border test + enqueue neighbors | Pop cells in order, test for a non entrance border cell, then enqueue each open, unvisited neighbor one step farther. |
| 10 | 111.3 | 7.1 | Complexity / recap | Each cell is processed once: big O of rows times columns time, and the same order of space for queue and visited. |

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
