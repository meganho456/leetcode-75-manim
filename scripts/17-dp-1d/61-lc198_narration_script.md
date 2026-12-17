# 198. House Robber — Narration Script & Segment Manifest

Video: `lc198_house_robber_voiceover.mp4` (102.0s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 209 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 4.9 | Title / hook | House Robber. Pick houses to maximize the loot, but never two neighbors in a row. |
| 02 | 7.7 | 6.5 | Example: [2,7,9,3,1], take 2+9+1=12 | Houses hold two, seven, nine, three, and one. The best plan takes two, nine, and one, for twelve total. |
| 03 | 16.0 | 5.7 | Intuition: skip vs take | Walk left to right. At each house, you face one choice: skip it, or take it and skip its neighbor. |
| 04 | 25.0 | 8.9 | best[0]=2, best[1]=7 | Let best of i be the most collectible up to house i. House zero gives two. House one: skip for two, or take seven, so best is seven. |
| 05 | 35.9 | 7.1 | best[2]=max(7,2+9)=11 | House two holds nine. Skip and keep seven, or take nine plus the best before its neighbor, two. That gives eleven. |
| 06 | 43.3 | 7.1 | best[3]=11 skip, best[4]=12 | House three: taking gives ten, so skip and stay at eleven. House four: take one on top of eleven, reaching twelve. |
| 07 | 56.6 | 6.6 | Edge cases: one, two, ties | With one house, take it. With two, take the larger, never both. Equal values are fine; either plan may win. |
| 08 | 65.6 | 5.9 | Code: prev2/prev1 rolling values | In code we keep only two numbers: the best up to the previous house, and the best up to the one before that. |
| 09 | 75.3 | 7.1 | Code: max(skip, take), shift, return | For each amount, the new best is the maximum of skipping, or taking it plus the older value. Then shift both forward. |
| 10 | 86.2 | 7.2 | Complexity / recap | One pass gives linear time, and two variables give constant extra space. At every house: take it, or skip it. |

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
