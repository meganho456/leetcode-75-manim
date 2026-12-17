# 1732. Find the Highest Altitude — Narration Script & Segment Manifest

Video: `lc1732_find_the_highest_altitude_voiceover.mp4` (112.4s, 1920×1080@30)
Narration: **generic synthetic English voice (Kokoro af_heart)**. It is not
Megan's voice and not a clone of anyone's voice.
Script: 10 segments, written to be spoken (numbers and symbols spelled as
they should sound). Mixed loudness-normalized to about −16 LUFS
(measured -16.1 LUFS integrated, true peak -1.5 dB, no clipping).

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.6 | 7.5 | Title / hook | Find the Highest Altitude. A biker starts at altitude zero, and each gain value says how much the altitude changes. |
| 02 | 11.0 | 7.5 | Example gains | Our gains are two, three, minus four, five, minus two, minus three. Positive climbs, negative descends. Where is the peak? |
| 03 | 22.0 | 7.6 | Intuition: running prefix sum | Altitude is a running total: a prefix sum of the gains. Track the current altitude and the highest value seen so far. |
| 04 | 33.0 | 7.1 | Climb to altitude 5 | Start at zero. Add two, then three: the path climbs to altitude five, and that becomes the highest point so far. |
| 05 | 44.0 | 7.0 | Dip to 1, climb to peak 6 | Minus four drops us to one, but then plus five climbs to six, a new highest point. Mark it before moving on. |
| 06 | 55.0 | 5.9 | Descend, highest stays 6 | The last gains descend to four, then one. Nothing beats six, so the highest altitude is six. |
| 07 | 66.0 | 7.0 | Edge case: all gains negative, answer 0 | Edge case: if every gain is negative, the biker only descends, and the starting altitude, zero, is the answer. |
| 08 | 77.0 | 5.6 | Code: accumulate altitude | In code, start both altitude and highest at zero. For each gain, add it to the altitude. |
| 09 | 88.0 | 6.8 | Code: track highest, return it | After every step, highest becomes the maximum of itself and the current altitude. Return highest at the end. |
| 10 | 99.0 | 7.3 | Complexity / recap | One pass: big O of n time and constant extra space. A running prefix sum, and never forget the starting zero. |

Audio for each segment is in `narration_segments_kokoro/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced final was
made by delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, true-peak ceiling −1.5 dB), and copying the rendered video
stream unchanged (AAC audio).

## Regenerating narration later

The public series uses a generic synthetic English voice (Kokoro af_heart)
— no voice cloning and no re-recording. This manifest keeps the exact text,
start times and segment files so the narration can be regenerated if ever
needed: synthesize each segment above, place it at its start time,
loudness-normalize, and re-mux onto the same video — the picture does not
need to be re-rendered.

## Notes

- Keep this manifest with the video: it is the single source of truth for
  what is said, when, and which file replaces which segment.
- Review-before-publish only: nothing has been uploaded or published.
