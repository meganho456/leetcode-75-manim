# 2390. Removing Stars From a String — Narration Script & Segment Manifest

Video: `lc2390_removing_stars_voiceover.mp4` (109.3s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**,
Apache-2.0). It is **not** Megan's voice and not a clone of it.
Script: 241 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.35 | 6.34 | Title / hook | Removing Stars From a String. Every star erases itself, and the closest surviving letter before it. |
| 02 | 6.94 | 9.22 | Example + rule | A, B, star, C, D, star, star, E, F becomes A, E, F. The three stars remove B, then D, then C, and the survivors keep their order. |
| 03 | 16.40 | 5.61 | Intuition: stack of survivors | Use a stack. Scan the string left to right, and let the stack hold every letter that is still alive. |
| 04 | 24.48 | 8.21 | Push a, b; star pops b; push c, d | A pushes on, then B pushes on top. A star pops B straight back off. Then C and D push, so the stack reads A, C, D. |
| 05 | 41.02 | 7.70 | Stars pop d then c; push e, f | The next star pops D. One more star finds C on top, so C is erased too. Then E and F push on beside the A. |
| 06 | 55.48 | 5.53 | Join the stack | No stars remain. Joining the stack from bottom to top gives A, E, F. That is the answer. |
| 07 | 61.26 | 10.84 | Edge cases: all erased / no stars | Edge cases behave. A star, B star erases everything and returns the empty string. With no stars at all, every letter simply pushes and passes through untouched. |
| 08 | 75.72 | 8.73 | Code: pop on star | In code, one pass over the string with a list as the stack. A star pops the most recent survivor, which is exactly the letter it must erase. |
| 09 | 85.92 | 8.87 | Code: append + join | Any other character is appended. The stars are guaranteed valid, so the pop never fails, and joining the stack rebuilds the survivors in order. |
| 10 | 95.04 | 8.23 | Complexity / recap | One scan is big O of n time, with up to big O of n space for the stack. Letters push, stars pop, then join what survives. |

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
