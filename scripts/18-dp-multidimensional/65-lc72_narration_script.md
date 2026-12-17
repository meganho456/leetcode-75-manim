# 72. Edit Distance — Narration Script & Segment Manifest

Video: `lc72_edit_distance_voiceover.mp4` (100.6s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 235 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 9.0 | Title / hook | Edit Distance. Turn one word into another using insert, delete, and replace, each costing one. Use as few operations as possible. |
| 02 | 9.7 | 8.0 | Example flour to flower, 2 edits | Turn flour into flower. Replace u with w, then insert e before the r. Two operations, and no single edit can do it. |
| 03 | 18.0 | 8.4 | Intuition: dp[i][j] prefixes, three neighbors | Compare prefixes. Let d p of i, j be the cheapest way to turn the first i letters of flour into the first j letters of flower. |
| 04 | 28.9 | 8.6 | Base row/column count up (insert/delete) | Turning a prefix into empty means deleting every letter, and building from empty means inserting. So the first row and column simply count up. |
| 05 | 37.8 | 8.5 | f, l, o match, diagonal copies free | The letters f, l, and o already match, so those diagonal cells copy the cost for free. The table stays at zero along the match. |
| 06 | 47.3 | 9.7 | u vs w replace wins, table finishes at 2 | At u versus w, take one plus the cheapest neighbor: delete above, insert left, replace diagonally. Replacing wins, and the table finishes at two. |
| 07 | 58.2 | 8.9 | Edge cases: identical, empty, no matches | Identical words cost zero. An empty word costs the other word's length, all insertions. With no matches at all, replace letter by letter. |
| 08 | 67.6 | 7.4 | Code: previous row counts up | In code, keep the previous row, starting as zero, one, two, up to the second word's length: the cost of building from empty. |
| 09 | 75.8 | 8.9 | Code: copy diagonal or 1+min of three | Each cell copies the diagonal on a match; otherwise one plus the minimum of delete, insert, and replace. Then swap rows and continue. |
| 10 | 85.0 | 8.0 | Complexity / recap | Every cell is filled once: m times n time, and one stored row gives order n space. Three neighbors, three possible edits. |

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
