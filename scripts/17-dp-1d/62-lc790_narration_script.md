# 790. Domino and Tromino Tiling — Narration Script & Segment Manifest

Video: `lc790_domino_and_tromino_tiling_voiceover.mp4` (106.6s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 242 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.9 | Title / hook | Domino and Tromino Tiling. Count the ways to fill a two-by-n board with dominoes and L-shaped trominoes. |
| 02 | 8.2 | 6.8 | Counts n=1..4: 1,2,5,11 | For n equals one, two, and three, the counts are one, two, and five. For n equals four, the answer is eleven. |
| 03 | 17.1 | 6.5 | Intuition: corner sticks out, two states | One state is not enough, because a tromino can leave a single corner cell sticking out. So we track two states. |
| 04 | 24.1 | 6.5 | Definitions f[n] full, g[n] corner filled | Call f of n the tilings of a full board, and g of n the tilings when one corner cell is already filled. |
| 05 | 33.3 | 8.7 | Three ways to finish f[n] | To finish a full board, add a vertical domino, or two horizontal dominoes, or a tromino in either mirror direction, leaving a g state. |
| 06 | 42.8 | 6.8 | f[n]=f[n-1]+f[n-2]+2g[n-1] | So f of n equals f of n minus one, plus f of n minus two, plus twice g of n minus one. |
| 07 | 49.9 | 12.1 | g[n]=g[n-1]+f[n-2], table to 11 | For g, a domino keeps the corner state, and a tromino closes it: g of n equals g of n minus one plus f of n minus two. The table then gives eleven for n equals four. |
| 08 | 65.3 | 11.0 | Edge cases: f[0]=1, g[1]=0, modulo | Base cases: an empty board counts as one way, and g of one is zero, since a lone cell cannot be tiled. Large answers are taken modulo ten to the nine plus seven. |
| 09 | 78.0 | 8.7 | Code: iterate last f/g values | In code, iterate upward, keeping the last two f values and the latest g, updating both recurrences each step, then return the final f. |
| 10 | 90.6 | 6.2 | Complexity / recap | That is linear time and constant extra space. Two states capture every way the right edge can look. |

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
