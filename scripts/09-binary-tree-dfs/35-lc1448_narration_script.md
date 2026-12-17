# 1448. Count Good Nodes in Binary Tree — Narration Script & Segment Manifest

Video: `lc1448_count_good_nodes_voiceover.mp4` (106.3s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 210 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to
−16.06 LUFS with true peak −1.43 dB. Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 5.29 | Title / hook | Count Good Nodes in Binary Tree. A node is good when nothing above it on its path is bigger. |
| 02 | 5.97 | 6.27 | Example | In our tree, three sits at the root, with five and four below it. Five of the seven nodes will turn out good. |
| 03 | 12.53 | 7.59 | Intuition: carry max-so-far | Carry one number down each path: the maximum seen so far. If the current value is at least that maximum, stamp it good. |
| 04 | 21.47 | 7.45 | Root + left branch | Root three is good. Down the left, five beats three, the next five ties the maximum and still counts, but two falls short. |
| 05 | 42.33 | 7.34 | Backtrack: max resets per branch | Now backtrack. The maximum resets to the root's three, so four on the right is good, even though a five exists elsewhere. |
| 06 | 52.8 | 5.55 | Finish right branch, total | One is not good, but the final four ties its path maximum. Five good nodes in total. |
| 07 | 62.97 | 8.19 | Edge cases | Edge cases: a single node is always good, a strictly decreasing chain has only the root, and equal values always count. |
| 08 | 74.87 | 7.34 | Code: >= test, update max | In code, depth-first search carries max so far. Greater than or equal means good; then pass down the larger of the two. |
| 09 | 84.67 | 6.17 | Code: argument, not global | Each branch gets its own maximum, because the value travels as an argument, never as a shared global. |
| 10 | 93.17 | 7.34 | Complexity / recap | Every node visited once: big O of n time, big O of h space for the recursion stack. Carry the maximum down. |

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
