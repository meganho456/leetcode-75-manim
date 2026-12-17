# 309. Best Time to Buy and Sell Stock with Cooldown — Narration Script & Segment Manifest

Video: `lc309_stock_cooldown_voiceover.mp4` (100.0s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 211 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 5.7 | Title / hook | Stock with Cooldown. Trade as often as you like, but after selling, you must sit out one full day. |
| 02 | 8.0 | 7.3 | Example [2,5,3,1,4], profit 3+3=6 | Prices are two, five, three, one, four. Buy at two, sell at five, rest a day, buy at one, sell at four: profit six. |
| 03 | 16.8 | 5.3 | Three states hold/sold/rest | Track three states each day: holding a share, just sold today, or resting and free to buy. |
| 04 | 23.9 | 7.8 | Transition formulas from yesterday | From resting you may buy. From holding you may sell, which forces tomorrow's rest. Resting also carries yesterday's sale forward. |
| 05 | 35.1 | 8.3 | Table days 0-2, cooldown | Day zero, buy at two: hold is minus two. Day one, sell at five: sold is three. Day two is cooldown, so rest becomes three. |
| 06 | 46.1 | 6.8 | Table days 3-4, sold=6 | Day three, buy at one from that rest: hold becomes two. Day four, sell at four: sold reaches six, our answer. |
| 07 | 54.6 | 8.1 | Edge cases: falling, one day, cooldown trap | If prices only fall, never buy, and the answer is zero. One day alone also gives zero, since a sale needs a later day. |
| 08 | 65.5 | 6.2 | Code: hold=-inf, sold=rest=0 | In code, hold starts at negative infinity, while sold and rest start at zero, before any trading day. |
| 09 | 72.5 | 8.9 | Code: tuple update, return max(sold,rest) | Each price updates all three states from yesterday's values at once, so today's sale cannot fund today's buy. Return the better of sold and rest. |
| 10 | 84.2 | 7.5 | Complexity / recap | One pass over the days gives linear time and constant extra space. Three states enforce the cooldown automatically. |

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
