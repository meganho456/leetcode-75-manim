# 1004. Max Consecutive Ones III — Narration Script & Segment Manifest

Video: `lc1004_max_consecutive_ones_iii_voiceover.mp4` (112.4s, 1920×1080@30)
Narration: **generic synthetic English voice (Kokoro af_heart)**. It is not
Megan's voice and not a clone of anyone's voice.
Script: 10 segments, written to be spoken (numbers and symbols spelled as
they should sound). Mixed loudness-normalized to about −16 LUFS
(measured -16.1 LUFS integrated, true peak -1.5 dB, no clipping).

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.6 | 7.0 | Title / hook | Max Consecutive Ones Three. You may flip up to k zeros into ones. What is the longest run of ones you can build? |
| 02 | 11.0 | 7.9 | Example | Here the array is zero, one, one, zero, one, one, zero, one, one, one, and k is one. Only one zero may flip. |
| 03 | 22.0 | 8.1 | Intuition: window with at most k zeros | Keep a sliding window that contains at most k zeros. Everything inside can become ones, so its length is a candidate answer. |
| 04 | 33.0 | 6.5 | Expand right, best = 3 | Expand the right edge. The first zero is allowed, and the window grows to length three. Best so far: three. |
| 05 | 44.0 | 6.7 | Second zero: shrink past older zero | A second zero breaks the budget. Shrink from the left, past the older zero, until only one zero remains. |
| 06 | 55.0 | 6.9 | Expand/shrink to the end, best = 6 | Keep expanding and shrinking this way. Each index enters and leaves once, and the best window reaches length six. |
| 07 | 66.0 | 7.8 | Edge cases: k = 0 and k covers all zeros | Edge cases: with k equal to zero, no flips are allowed. If k covers every zero, the whole array becomes the answer. |
| 08 | 77.0 | 8.0 | Code: zero counter and shrink loop | In code, count the zeros as the right pointer moves. While the count exceeds k, move the left pointer and drop zeros it passes. |
| 09 | 88.0 | 6.3 | Code: update best length | After each repair, the window is valid again, so update the best length with right minus left plus one. |
| 10 | 99.0 | 7.2 | Complexity / recap | One pass gives big O of n time and constant extra space. Remember: at most k zeros inside the window. |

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
