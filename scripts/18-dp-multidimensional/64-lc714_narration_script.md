# 714. Best Time to Buy and Sell Stock with Transaction Fee — Narration Script & Segment Manifest

Video: `lc714_stock_with_transaction_fee_voiceover.mp4` (99.5s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 229 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 7.8 | Title / hook | Best Time to Buy and Sell Stock, with a transaction fee. Trade as often as you like, but every completed sale costs a fee. |
| 02 | 8.5 | 8.6 | Example prices, fee 2, two trades = 9 | Prices are two, five, three, nine, five, eleven, with a fee of two. Buy at two, sell at nine; buy at five, sell at eleven. Profit nine. |
| 03 | 17.5 | 7.1 | Intuition: cash vs hold states | Track two states each day: cash, the best profit while holding nothing, and hold, the best profit while holding one share. |
| 04 | 25.0 | 7.7 | Transitions: buy, sell minus fee, rest | From hold, selling gives price minus fee. From cash, buying subtracts the price. Doing nothing keeps whichever state you are in. |
| 05 | 33.8 | 8.5 | Walk days 0-2: buy 2, hold through 5 and 3 | Day one: buy at two, so hold is minus two. At five, selling nets one, but holding on is still better. At three, nothing improves. |
| 06 | 43.8 | 8.3 | Walk days 3-5: sell 9, rebuy 5, sell 11 = 9 | At nine, selling jumps cash to five. At five, rebuying lifts hold to zero. At eleven, selling, minus the fee, reaches nine. |
| 07 | 56.4 | 8.6 | Edge cases: falling, fee eats gain, one day | If prices only fall, or the fee eats every gain, never trade: cash stays at zero. The fee is charged once per sale, never per day. |
| 08 | 65.9 | 7.6 | Code: cash=0, hold=-inf | In code, start with cash at zero and hold at negative infinity, meaning no share bought yet. Then scan the prices once. |
| 09 | 74.6 | 9.4 | Code: tuple update from yesterday's values | Each day, update both states together: sell into cash, or buy into hold, always using yesterday's values. The tuple assignment guarantees that. |
| 10 | 84.4 | 7.8 | Complexity / recap | One pass gives linear time and constant extra space. Two states, cash or hold, remember everything the future needs. |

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
