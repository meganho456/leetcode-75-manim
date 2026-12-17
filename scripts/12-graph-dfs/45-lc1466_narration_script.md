# 1466. Reorder Routes to Make All Paths Lead to the City Zero — Narration Script & Segment Manifest

Video: `lc1466_reorder_routes_voiceover.mp4` (93.4s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 173 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.4 | Title / hook | Reorder Routes to City Zero. Flip the fewest one-way roads so every city can drive home to zero. |
| 02 | 7.1 | 6.4 | Example: 6 cities, 2 wrong roads | In this tree of six cities, two roads point away from zero. Flip those two, and everyone can reach home. |
| 03 | 16.8 | 6.1 | Intuition: walk out from 0 | The trick: walk out from zero, pretending roads are two-way. The arrow direction then tells you the cost. |
| 04 | 27.2 | 5.5 | DFS: roads 1→0, 3→1 kept | Roads one to zero and three to one point homeward. We walk against them, so they need no flip. |
| 05 | 36.4 | 5.1 | Flip 0→2, keep 4→2 | But zero to two points away, so flip it. Four to two already points homeward, so keep it. |
| 06 | 42.5 | 5.0 | Flip 4→5, done | Four to five points away as well. Flip it too, and every city can now reach zero. |
| 07 | 50.6 | 6.8 | Edge cases: already correct, single city | Edge cases: if every road already points home, the answer is zero. A single city also needs zero. |
| 08 | 60.7 | 6.2 | Code: tag directions with cost | In code, store each road in both directions. With the arrow costs one flip; against it costs zero. |
| 09 | 70.1 | 6.3 | Code: stack walk sums costs | Then walk from zero with a stack, adding each road's cost. Every road is forced, so the total is minimal. |
| 10 | 79.6 | 7.4 | Complexity / recap | Each road is examined once: big O of n time. The adjacency list and visited set use big O of n space. |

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
