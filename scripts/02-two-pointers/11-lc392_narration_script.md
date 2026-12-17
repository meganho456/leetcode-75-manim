# 392. Is Subsequence — Narration Script & Segment Manifest

Video: `lc392_is_subsequence_voiceover.mp4` (101.2s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 232 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1 dB (measured values in the batch
review notes). Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Target duration (s) | Beat | Exact spoken text |
|---|-----------|---------------------|------|-------------------|
| 01 | 0.4 | 4.5 | Title / hook | Is Subsequence. Can one word hide inside another, with its letters in order? |
| 02 | 5.7 | 8.2 | Example + rule | Cat hides in crabat: C, then A, then T, so the answer is true. Gaps are allowed, but the order can never change or go backwards. |
| 03 | 15.6 | 6.3 | Intuition: i waits, j scans | Pointer I waits on the letter we need from S. Pointer J scans T, and I moves only when they match. |
| 04 | 24.6 | 7.1 | C matches, R skipped, A matches | J finds C immediately, so I steps to A. R is not A, so J keeps scanning, and then A matches and links up. |
| 05 | 36.8 | 7.6 | B and second A skipped, T matches | Now we need T. B is skipped, and the second A is skipped too, because order matters. Finally, T matches the last letter. |
| 06 | 48.4 | 6.4 | Verdict + greedy note | I reached the end of S, so return true. Taking the earliest match is always safe; it leaves the most room. |
| 07 | 57.0 | 10.5 | Edge cases: empty / not found | Empty S is always true: it needs no letters at all. But dog inside god is false. The D matches last, and then no O follows. Same letters, wrong order. |
| 08 | 70.0 | 7.1 | Code: scan | In code, I counts how much of S has matched. Each character of T gets one look, and a match advances I by one. |
| 09 | 79.6 | 6.2 | Code: guard + return | The guard, I less than the length of S, stops us reading past the end, and equality at the finish means found. |
| 10 | 88.8 | 8.4 | Complexity / recap | One pass over T is big O of the length of T, with big O of one space. Wait for the letter you need; scan T exactly once. |

Audio for each segment is in `narration_segments_kokoro/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced final was
made by delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, true-peak ceiling −1.5 dB), and copying the rendered video
stream unchanged (AAC audio).

## Regenerating narration later

The numbered segments and this manifest are kept so the narration can be
regenerated with the same (or another) synthetic voice engine if needed:
synthesize
each segment above as its own file named `01`, `02`, … `10`, aiming roughly
for the target durations above (±1 second is fine), then loudness-normalize,
place each at its start time, and re-mux onto the same video — the picture
does not need to be re-rendered. No voice cloning is set up or used.
Synthetic-voice disclosure should accompany any published video.

## Notes

- Keep this manifest with the video: it is the single source of truth for
  what is said, when, and which file replaces which segment.
- Sync is beat-level: a segment may start a second or so before or after
  the exact visual it describes; on-screen captions carry the exact beat.
- Review-before-publish only: nothing has been uploaded or published.
