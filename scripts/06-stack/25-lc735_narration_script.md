# 735. Asteroid Collision — Narration Script & Segment Manifest

Video: `lc735_asteroid_collision_voiceover.mp4` (102.8s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**,
Apache-2.0). It is **not** Megan's voice and not a clone of it.
Script: 249 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.35 | 6.38 | Title / hook | Asteroid Collision. The sign is the direction, the size is the strength, and head-on meetings break rocks. |
| 02 | 6.98 | 8.43 | Example + rule | Eight, minus four, six, minus six, three becomes just eight and three. Eight crushes minus four, and the two sixes destroy each other. |
| 03 | 15.75 | 7.79 | Intuition: survivor stack | Feed the rocks in one by one, keeping the current survivors on a stack. Only a leftward rock can crash into a rightward survivor. |
| 04 | 24.38 | 10.71 | 8 settles, -4 breaks, 6 settles | Eight flies right with nobody ahead, so it settles. Minus four flies left into it, but eight is bigger, so minus four breaks. Six flies right, away from eight, and settles. |
| 05 | 38.18 | 9.58 | -6 and 6 both explode, 3 settles | Minus six meets the six head-on at equal size, so both explode. Eight is still the only survivor, and then three flies right and settles beside it. |
| 06 | 48.98 | 4.54 | Survivors [8, 3] | No rocks are left. The survivors, in their original order, are eight and three. |
| 07 | 54.18 | 11.50 | Edge cases: same direction / chain crash | Edge cases: rocks all flying the same direction never meet, so they all survive. And one leftward rock can fight several survivors in a row, breaking the two before bouncing off the ten. |
| 08 | 69.22 | 10.33 | Code: fight loop | In code, each rock fights only while it flies left into a rightward top of stack. A smaller top pops and the fight continues; an equal top pops and both are gone. |
| 09 | 79.80 | 7.85 | Code: while-else append | The while-else appends the rock only if it never broke. Meeting a bigger survivor triggers break, because the newcomer has been destroyed. |
| 10 | 88.12 | 8.43 | Complexity / recap | Every rock is pushed and popped at most once, so this is big O of n time and space. Leftward rocks fight the top; survivors settle. |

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
- Review-before-publish only: nothing has been uploaded or published.
