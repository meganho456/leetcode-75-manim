# 1143. Longest Common Subsequence — Narration Script & Segment Manifest

Video: `lc1143_longest_common_subsequence_voiceover.mp4` (93.4s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 218 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 5.5 | Title / hook | Longest Common Subsequence. Find the longest sequence hidden, in order, inside both strings. |
| 02 | 7.0 | 5.6 | Example planet/plate, keep plat = 4 | Take planet and plate. We can keep p, l, a, t from both, in order, so the answer is four. |
| 03 | 12.9 | 7.7 | Intuition: dp[i][j] prefixes, match vs differ | Compare prefixes. Let d p of i, j be the best answer for the first i letters of one string and first j of the other. |
| 04 | 23.8 | 8.5 | Zero row/col; p, l, a diagonal matches | An empty prefix matches nothing, so the first row and column are zero. Then p, l, and a match diagonally, climbing one, two, three. |
| 05 | 34.9 | 6.8 | n row carries max, e matches to 4 | The letter n matches nothing in plate, so its row just carries the best value from above or the left. No growth. |
| 06 | 43.5 | 8.4 | t matches, answer 4, backtrack plat | The final t matches, jumping diagonally to four. Tracing the arrows back spells p, l, a, t: the subsequence itself. |
| 07 | 52.7 | 7.5 | Edge cases: none shared, identical, inside | If the strings share no letters, the answer is zero. If they are identical, the whole string matches, diagonally all the way. |
| 08 | 61.6 | 7.7 | Code: previous row of zeros | In code, keep just the previous row of the table. Start it as all zeros, one entry per column, plus the empty prefix. |
| 09 | 69.6 | 7.4 | Code: diagonal+1 vs max(above,left), swap | For each new row, a match adds one to the diagonal; otherwise take the larger of above and left. Then swap rows. |
| 10 | 77.6 | 9.0 | Complexity / recap | Every cell is filled once, so time is m times n, and one stored row means order n extra space. Match diagonally, or carry the best. |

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
