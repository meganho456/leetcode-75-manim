# 901. Online Stock Span — Narration Script & Segment Manifest

Video: `lc901_online_stock_span_voiceover.mp4` (110.3s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 201 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 7.2 | Title / hook | Online Stock Span. Prices arrive one at a time; for each, how many consecutive days up to today were no higher? |
| 02 | 9.0 | 7.3 | Example [90,80,85,70,75,95] -> spans [1,1,2,1,2,6] | For ninety, eighty, eighty-five, seventy, seventy-five, ninety-five, the spans are one, one, two, one, two, and six. |
| 03 | 17.3 | 8.3 | Intuition: compress finished runs | Walking backward every day rechecks old prices. Instead, compress each finished run into one stack entry that remembers its length. |
| 04 | 26.1 | 6.8 | (price, span) entries; merge while top <= today | Each entry stores a price and its span. While the top price is less than or equal to today's, merge its span. |
| 05 | 37.2 | 7.6 | 90:1, 80:1, 85 absorbs 80 -> 2 | Ninety spans one, eighty spans one. Eighty-five absorbs eighty, so its span becomes two, below ninety on the stack. |
| 06 | 47.9 | 8.2 | 70:1, 75 absorbs 70 -> 2; 85/90 block | Seventy spans one. Seventy-five absorbs seventy and also spans two, while eighty-five and ninety still block anything further back. |
| 07 | 57.6 | 7.6 | 95 absorbs 75,85,90 -> span 6 | Ninety-five absorbs seventy-five, eighty-five, and ninety. One plus two plus two plus one gives a span of six. |
| 08 | 70.2 | 8.0 | Edge: equal merges (<=); falling -> 1 each | Equal prices merge too, because the rule is less than or equal. Strictly falling prices each span only themselves: one. |
| 09 | 82.3 | 7.2 | Code: span=1, pop/add <=, push (price, span) | In code, start span at one, pop and add every entry priced at or below today, then push today's price and span. |
| 10 | 94.5 | 9.8 | Complexity / recap + series finale 75/75 | Each price is pushed and popped once: amortized linear time, linear space. And that completes the series: seventy-five of seventy-five. Thanks for watching! |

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
