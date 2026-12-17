# 11. Container With Most Water — Narration Script & Segment Manifest

Video: `lc11_container_with_most_water_voiceover.mp4` (105.9s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 244 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1 dB (measured values in the batch
review notes). Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Target duration (s) | Beat | Exact spoken text |
|---|-----------|---------------------|------|-------------------|
| 01 | 0.4 | 4.9 | Title / hook | Container With Most Water. Two walls, and as much water between them as possible. |
| 02 | 5.7 | 8.3 | Example + rule | For three, one, six, two, eight, four, seven, the best pair is six and seven, holding twenty-four. Area is width times the shorter height. |
| 03 | 15.0 | 8.0 | Intuition: start widest | Trying every pair takes n squared checks. Instead, start with the widest pair: left and right at the two ends, maximum width. |
| 04 | 23.3 | 9.7 | Areas 18 then 5 | Width six, shorter height three: area eighteen. The three is the bottleneck, so move left. Next, width five but height one: area five. Move left again. |
| 05 | 36.0 | 9.2 | Best 24, then 6 | Six against seven gives width four times six, twenty-four: a new best. Six is shorter, so left moves. Width three, height two gives only six. |
| 06 | 48.5 | 12.7 | 14, last pair, why shorter | Eight against seven holds fourteen, so right, the shorter wall, moves in. The last pair holds four; best stays twenty-four. Moving the taller wall never helps: width shrinks, and the shorter wall still caps the height. |
| 07 | 65.0 | 7.7 | Edge case: two lines | With only two lines, there is one pair: width one, shorter height three, area three. The same loop handles it, no special case. |
| 08 | 74.0 | 7.9 | Code: score each pair | In code, left and right start at the ends and best starts at zero. Each step scores the current pair: distance times the shorter height. |
| 09 | 83.8 | 7.3 | Code: move shorter | Keep the maximum, then move whichever wall is shorter. On a tie, either side may move; when the pointers meet, we are done. |
| 10 | 93.0 | 8.5 | Complexity / recap | Each pointer moves at most n steps: big O of n time, big O of one space. Start widest, and always move the shorter wall inward. |

Audio for each segment is in `narration_segments_kokoro/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced final was
made by delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, true-peak ceiling −1.5 dB), and copying the rendered video
stream unchanged (AAC audio).

## Regenerating narration later

The numbered segments and this manifest are kept so the narration can be
regenerated with the same (or another) synthetic voice engine if needed:
synthesize
each segment above as its own file named `01`, `02`, … `10`, aiming roughly
for the target durations above (±1 second is fine), then loudness-normalize,
place each at its start time, and re-mux onto the same video — the picture
does not need to be re-rendered. No voice cloning is set up or used.
Synthetic-voice disclosure should accompany any published video.

## Notes

- Keep this manifest with the video: it is the single source of truth for
  what is said, when, and which file replaces which segment.
- Sync is beat-level: a segment may start a second or so before or after
  the exact visual it describes; on-screen captions carry the exact beat.
- Review-before-publish only: nothing has been uploaded or published.
