# 2300. Successful Pairs of Spells and Potions — Narration Script & Segment Manifest

Video: `lc2300_successful_pairs_voiceover.mp4` (1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**, speed 1.0). It is
**not** Megan's voice and not a clone of it. No Aria, no voice cloning.
Script: 218 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 8.04 | Title / hook | Successful Pairs of Spells and Potions. For each spell, count the potions strong enough that their product reaches the success threshold. |
| 02 | 8.77 | 8.02 | Example spells/potions/success | Spells four, two, and seven. Potions five, one, three, two, six. Success is twelve, and the answer will be three, one, four. |
| 03 | 18.4 | 7.27 | Intuition: sort once, threshold | Checking every pair repeats work. Sort the potions once: then each spell only needs the first potion that is strong enough. |
| 04 | 27.9 | 7.98 | Spell 4 need 3, bisect walk | For spell four, the potion must be at least three, since twelve divided by four is three. Binary search finds three at index two. |
| 05 | 39.63 | 7.72 | Suffix count 3; spell 2 need 6 count 1 | Everything from index two onward works, so spell four scores three. Spell two needs a potion of six: only one qualifies. |
| 06 | 51.87 | 8.13 | Spell 7 need 2 count 4, answer | Spell seven needs just two, because seven times two is fourteen. Four potions qualify, completing the answer: three, one, four. |
| 07 | 61.37 | 9.05 | Edge: equality, impossible, duplicates | Exact equality counts: four times three is twelve. If the needed strength exceeds every potion, the count is zero, and duplicates all count. |
| 08 | 71.93 | 8.32 | Code: sort + ceiling division | In code, sort the potions, then for each spell compute the minimum potion strength with ceiling division, avoiding floating point entirely. |
| 09 | 81.73 | 7.64 | Code: bisect_left + suffix count | Bisect left finds the first potion at or above that need. The count is the length minus that index: the whole suffix. |
| 10 | 90.63 | 8.36 | Complexity / recap | Sorting plus one binary search per spell: n log n plus m log n time. Sort once, threshold each spell, count the suffix. |

Audio for each segment is in `narration_segments_kokoro/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced final was
made by delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, true-peak ceiling −1.5 dB), padding audio to the full
video length, and copying the rendered video stream unchanged (AAC 160k).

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
