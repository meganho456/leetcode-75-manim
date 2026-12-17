# 739. Daily Temperatures — Narration Script & Segment Manifest

Video: `lc739_daily_temperatures_voiceover.mp4` (112.1s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 193 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.8 | Title / hook | Daily Temperatures. For each day, how many days must you wait until a strictly warmer day finally arrives? |
| 02 | 8.6 | 9.2 | Example [68,71,69,72,70,74,73] -> [1,2,1,2,1,0,0] | Take sixty-eight, seventy-one, sixty-nine, seventy-two, seventy, seventy-four, seventy-three. The waits are one, two, one, two, one, zero, zero. |
| 03 | 18.1 | 7.8 | Intuition: keep unresolved days | Scanning forward from every day repeats the same comparisons. Instead, keep only the days still waiting for something warmer. |
| 04 | 26.2 | 7.2 | Decreasing stack; warmth pops colder top | Those waiting days sit on a stack in decreasing temperature order. A new warmer day resolves every colder day on top. |
| 05 | 36.6 | 7.9 | 68 popped by 71; 71,69 wait | Sixty-eight waits, then seventy-one pops it: wait one. Seventy-one and sixty-nine are now waiting, hottest at the bottom. |
| 06 | 48.0 | 7.7 | 72 pops 69 (1) then 71 (2) | Seventy-two is warmer than both. It pops sixty-nine with wait one, then seventy-one with wait two, and joins the stack. |
| 07 | 57.6 | 8.2 | 74 pops 70,72; 74,73 stay 0 | Seventy waits, seventy-four pops it and seventy-two, waits one and two. Seventy-four and seventy-three never get warmer, so zero. |
| 08 | 72.2 | 7.8 | Edge: equal not warmer; decreasing/single -> 0 | Equal is not warmer, so equal days stay waiting. A strictly decreasing run, or a single day, leaves every answer zero. |
| 09 | 84.1 | 7.3 | Code: indices, pop while colder, ans[j]=i-j | In code, store indices. While the stack top is colder than today, pop it and record today's index minus that index. |
| 10 | 96.3 | 7.5 | Complexity / recap | Each index is pushed and popped once: linear time, linear space. A decreasing stack remembers everyone still waiting. |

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
