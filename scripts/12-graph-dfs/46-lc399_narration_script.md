# 399. Evaluate Division — Narration Script & Segment Manifest

Video: `lc399_evaluate_division_voiceover.mp4` (91.4s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 174 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.5 | Title / hook | Evaluate Division. Given a few ratios between variables, answer new ratios by chaining the ones you know. |
| 02 | 7.2 | 5.7 | Example: a/b=2, b/c=3, c/d=0.5 | We know a over b is two, b over c is three, c over d is a half. So a over d is three. |
| 03 | 17.0 | 6.6 | Intuition: weighted graph, reciprocals | Make each variable a node and each ratio a weighted arrow. The reverse arrow carries the reciprocal weight. |
| 04 | 27.6 | 6.5 | Path a→b→c, product 6 | To answer a over d, walk from a and multiply. Times two to b, then times three to c: product six. |
| 05 | 34.4 | 5.5 | Hop c→d, product 3 | One more hop, c to d, multiplies by a half. We arrive at d with a product of three. |
| 06 | 41.4 | 7.0 | Reverse query d/a = 1/3 | Walking backward uses the reciprocal arrows instead. D over a is two times a third times a half: one third. |
| 07 | 48.7 | 6.6 | Edge cases: unknown, disconnected, x/x | Unknown or disconnected variables answer minus one. But a known variable over itself is exactly one. |
| 08 | 59.1 | 5.7 | Code: build both arrows | In code, build the graph with both arrows: forward stores v, and backward stores one over v. |
| 09 | 68.3 | 6.8 | Code: DFS carries product | Depth-first search carries the running product to the target. Unknown variables short-circuit straight to minus one. |
| 10 | 77.6 | 6.4 | Complexity / recap | Each query walks the graph once, and storing the graph takes space proportional to its variables and equations. |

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
