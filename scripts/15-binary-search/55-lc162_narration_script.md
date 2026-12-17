# 162. Find Peak Element — Narration Script & Segment Manifest

Video: `lc162_find_peak_element_voiceover.mp4` (96.3s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 188 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.5 dB (measured −16.05 LUFS, true peak −1.45 dBTP).
Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.3 | 4.74 | Title / hook | Find Peak Element. A peak beats both neighbours, and we must find one fast. |
| 02 | 6.1 | 6.57 | Example [1,2,4,3,5,6,2], peak index 5 | Take one, two, four, three, five, six, two. Six at index five beats five and two, so it is a peak. |
| 03 | 13.3 | 6.57 | Intuition: slope at mid points to a peak | Compare the middle with its right neighbour. Uphill, a peak lies right. Downhill, a peak is at the middle or left. |
| 04 | 25.2 | 6.46 | mid=3, 3<5 uphill, lo=4 | Low zero, high six, mid three. Three is below five, so the slope rises and we discard the left half. |
| 05 | 33.3 | 5.93 | mid=5, 6>2 downhill, hi=5 | Now mid is five: six beats two, downhill. The peak is at mid or left, so high moves to five. |
| 06 | 41.5 | 6.53 | mid=4, 5<6 uphill, lo=5=hi | Mid four: five below six, uphill again. Low jumps to five, meets high, and index five is our peak. |
| 07 | 51.8 | 7.51 | Edge: single / rising / falling | A single element, an all-rising array, and an all-falling array all work: imagine minus infinity beyond both ends. |
| 08 | 62.2 | 7.04 | Code: slope comparison loop | In code, while low is below high, probe the middle. Uphill, move low past mid. Downhill, pull high back to mid. |
| 09 | 71.7 | 6.02 | Code: hi=mid not mid-1, return lo | High becomes mid, not mid minus one, because mid itself might be the peak. When they meet, return low. |
| 10 | 80.9 | 5.78 | Complexity / recap | Each step halves the range: log n time, constant extra space. Follow the uphill slope. |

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
