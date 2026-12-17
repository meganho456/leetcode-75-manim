# 1137. N-th Tribonacci Number — Narration Script & Segment Manifest

Video: `lc1137_nth_tribonacci_number_voiceover.mp4` (94.0s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**,
Apache-2.0). It is **not** Megan's voice and not a clone of it.
Script: 208 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.35 | 6.93 | Title / hook: three seeds | N-th Tribonacci Number. Three seeds are given, and every later term is the sum of the three terms before it. |
| 02 | 7.72 | 6.44 | Example n=6 → 13 | Find T of six. The sequence runs zero, one, one, two, four, seven, so T of six is thirteen. |
| 03 | 15.18 | 7.27 | Intuition: DP state/table | Plain recursion recomputes the same terms again and again. Instead, store each term once in a table, left to right. |
| 04 | 23.35 | 7.59 | Fill T3=2, T4=4 | T three adds one, one and zero: two. T four adds two, one and one: four. Each cell is computed exactly once. |
| 05 | 34.68 | 7.72 | Fill T5=7, T6=13 | T five adds four, two and one: seven. T six adds seven, four and two: thirteen, the answer for n equals six. |
| 06 | 46.42 | 7.30 | Rolling window a,b,c | Notice each step only reads the last three cells. So keep three variables, a, b and c, and slide them forward. |
| 07 | 55.28 | 6.17 | Edge: n=0,1,2 seeds | Edge cases: n of zero, one or two is answered straight from the seeds, and the loop never runs at all. |
| 08 | 64.35 | 6.78 | Code: guard + seeds | In code, guard n equals zero first, then load the three seeds, zero, one and one, into a, b and c. |
| 09 | 72.12 | 6.85 | Code: slide window | Each loop turn slides the window. The tuple update uses the old values, so nothing is overwritten too early. |
| 10 | 79.58 | 7.04 | Complexity / recap | One step per term: big O of n time, and big O of one extra space. Sum the last three; slide the window. |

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
