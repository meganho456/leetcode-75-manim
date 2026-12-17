# 841. Keys and Rooms — Narration Script & Segment Manifest

Video: `lc841_keys_and_rooms_voiceover.mp4` (109.1s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 234 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.4 | Title / hook | Keys and Rooms. You start in room zero holding its keys. Can those keys eventually open every room? |
| 02 | 7.4 | 7.4 | Example: rooms list as directed graph | Each room lists the keys inside it. Here room zero holds keys to rooms one and three, and chains lead onward from there. |
| 03 | 17.2 | 8.0 | Intuition: DFS + visited | Treat rooms as graph nodes and keys as directed edges. Depth-first search follows every key, while a visited set stops loops. |
| 04 | 25.5 | 6.7 | Seed stack and visited with room 0 | Start by marking room zero visited and putting it on the stack. Marking on push means no room is queued twice. |
| 05 | 32.5 | 6.5 | Pop 0, push keys 1 and 3 | Pop room zero and collect keys one and three. Both are new, so mark them visited and push them onto the stack. |
| 06 | 40.8 | 9.3 | Room 3 duplicate skipped; 1 unlocks 2, 2 unlocks 4 | Room three only points back to room one, already seen. Then room one unlocks two, and room two unlocks four. All five are visited, so return true. |
| 07 | 61.9 | 9.4 | Edge cases: unreachable room, duplicate keys | If one room has no incoming key chain, it stays unvisited and the answer is false. Duplicate keys are harmless because visited rooms are skipped. |
| 08 | 74.4 | 7.3 | Code: seed and loop | In code, seed the visited set and stack with room zero. While the stack is not empty, pop a room and inspect its keys. |
| 09 | 84.4 | 7.1 | Code: unseen keys, final count | For every key not yet seen, add it to visited and push it. At the end, compare the visited count with the number of rooms. |
| 10 | 94.5 | 8.4 | Complexity / recap | Each room and each key is processed once, so time is big O of n plus k. The stack and visited set use big O of n space. |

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
