# 216. Combination Sum III — Narration Script & Segment Manifest

Video: `lc216_combination_sum_iii_voiceover.mp4` (1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 177 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to
-16.07 LUFS with true peak -1.31 dB.
Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.1 | Title / hook | Combination Sum Three. Pick K distinct numbers from one to nine that add up to exactly N. |
| 02 | 7.5 | 5.1 | Example: k=3, n=7, only [1,2,4] | With K equals three and N equals seven, only one triple works: one, two, four. |
| 03 | 16.6 | 7.1 | Intuition: increasing path, prune | An increasing path prevents repeats and permutations. Choose, explore, undo, and prune hopeless branches. |
| 04 | 25.0 | 6.4 | Walk: 1, 2, try 3 short, 4 collects | Choose one, then two. Three makes six, too small, so undo it; four makes seven. Collect one, two, four. |
| 05 | 41.9 | 6.9 | Prune: 5 overshoots; [1,3] hopeless | Undo four and try five: the sum overshoots, so break. Back at one, three, even the smallest finish overshoots. |
| 06 | 57.0 | 6.7 | Start 2 pruned wholesale; done | Starting at two, the smallest triple is two, three, four, already nine. Every later start is worse, so stop. |
| 07 | 66.2 | 7.7 | Pruning rules / bounds | Pruning rules: overshoot means break, a full path must match N exactly, and impossible remainders end the branch early. |
| 08 | 76.0 | 5.4 | Code: dfs(start, total) | In code, depth-first search carries the next allowed start, the running sum, and the current path. |
| 09 | 83.4 | 6.9 | Code: try upward, recurse, pop | Try each candidate from start upward, recurse with the next number, then pop. Overshooting candidates break the loop. |
| 10 | 92.2 | 8.0 | Complexity / recap | There are at most nine-choose-K paths, so time is K times that count, with K extra space. Increasing paths, pruned early. |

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
