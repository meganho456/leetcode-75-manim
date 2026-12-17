# 17. Letter Combinations of a Phone Number — Narration Script & Segment Manifest

Video: `lc17_letter_combinations_voiceover.mp4` (1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 190 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to
-16.13 LUFS with true peak -1.38 dB.
Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.2 | Title / hook | Letter Combinations of a Phone Number. Each digit offers a few letters; list every string they can spell. |
| 02 | 7.8 | 5.4 | Example: digits 23, nine combos | Two means A B C, three means D E F: nine combinations, from A D to C F. |
| 03 | 17.4 | 6.5 | Intuition: tree, choose-explore-undo | Picture a tree. Each level answers one digit, and each branch picks one letter: choose, explore, then undo. |
| 04 | 24.7 | 6.2 | Branch a: ad, ae, af | Choose A, then explore D, E, and F in turn. Each full path is saved: A D, A E, A F. |
| 05 | 40.1 | 5.2 | Undo a, branch b | Now undo A and choose B. The same three endings give B D, B E, and B F. |
| 06 | 54.9 | 7.1 | Branch c: all nine collected | Finally choose C for C D, C E, and C F. All nine leaves collected, nothing repeated, nothing missed. |
| 07 | 75.6 | 6.2 | Edge: empty digits; four-letter keys | Edge cases: empty digits return an empty list, while seven alone gives P, Q, R, and S. |
| 08 | 85.3 | 6.7 | Code: key map, guard, dfs by position | In code, map each digit to its letters, return early on empty input, and depth-first search by position. |
| 09 | 93.5 | 6.2 | Code: append, recurse, pop | Append a letter, recurse to the next digit, then pop it. That pop is the undo that frees the next branch. |
| 10 | 102.4 | 6.5 | Complexity / recap | At most four to the n strings, each n long: big O of n times four to the n. Choose, explore, undo. |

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
