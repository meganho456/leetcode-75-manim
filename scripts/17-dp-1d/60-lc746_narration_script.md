# 746. Min Cost Climbing Stairs — Narration Script & Segment Manifest

Video: `lc746_min_cost_climbing_stairs_voiceover.mp4` (92.6s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**,
Apache-2.0). It is **not** Megan's voice and not a clone of it.
Script: 201 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.35 | 6.83 | Title / hook: pay per step | Min Cost Climbing Stairs. Each step has a price; start on step zero or one, then jump one or two steps. |
| 02 | 9.10 | 6.06 | Example [3,2,4,1] → 3 | Costs three, two, four, one. Start on step one, jump to step three, then the top: total cost three. |
| 03 | 17.15 | 5.91 | Intuition: dp state/transition | You arrive at a step from one below or two below, whichever route was cheaper, and then you pay this step. |
| 04 | 24.80 | 7.06 | dp0, dp1 starts; dp2=6 | Starting steps: d p zero is three, d p one is two. Step two costs four plus the cheaper start: six. |
| 05 | 35.00 | 6.29 | dp3=3; answer min=3 | Step three: one plus the cheaper of two and six is three. The top is one jump past either last step. |
| 06 | 44.70 | 6.61 | Rolling pair prev2/prev1 | Each new price only reads the previous two d p values, so two rolling variables replace the whole table. |
| 07 | 52.45 | 5.97 | Edge: two steps only | Edge case: with only two steps, take the cheaper start and jump straight to the top. The loop never runs. |
| 08 | 62.70 | 6.40 | Code: seed prev2/prev1 | In code, prev two and prev one start as the first two step costs: the two free choices of starting step. |
| 09 | 69.35 | 6.04 | Code: loop + min ending | Each step prices itself from the cheaper predecessor, the pair slides forward, and the cheaper ending wins. |
| 10 | 78.03 | 6.74 | Complexity / recap | Each step priced once: big O of n time, big O of one space. Cheapest way here, plus this step's cost. |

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
