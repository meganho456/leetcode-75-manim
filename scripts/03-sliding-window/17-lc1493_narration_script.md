# 1493. Longest Subarray of 1's After Deleting One Element — Narration Script & Segment Manifest

Video: `lc1493_longest_subarray_of_ones_voiceover.mp4` (112.5s, 1920×1080@30)
Narration: **generic synthetic English voice (Kokoro af_heart)**. It is not
Megan's voice and not a clone of anyone's voice.
Script: 10 segments, written to be spoken (numbers and symbols spelled as
they should sound). Mixed loudness-normalized to about −16 LUFS
(measured -16.1 LUFS integrated, true peak -1.4 dB, no clipping).

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.6 | 7.7 | Title / hook | Longest Subarray of Ones After Deleting One Element. You must delete exactly one element. How long a run of ones remains? |
| 02 | 11.0 | 7.9 | Example | Our array is one, zero, one, one, zero, one, one, one, zero, one, one. Deleting the right zero joins two runs. |
| 03 | 22.0 | 7.9 | Intuition: window with at most one zero | Think of a window holding at most one zero: that zero is the element we delete. The answer from a window is its length minus one. |
| 04 | 33.0 | 6.9 | Expand right, answer candidate 3 | Expand right. The first zero becomes the deleted element, and the window grows to four, giving an answer of three. |
| 05 | 44.0 | 6.6 | Second zero: shrink, new deleted element | A second zero appears, so shrink from the left past the older zero. Now the new zero is the one we delete. |
| 06 | 55.0 | 6.1 | To the end, best window 6, answer 5 | Continue to the end. The best window has length six, so deleting its zero leaves five ones in a row. |
| 07 | 66.0 | 6.2 | Edge case: all ones, answer n - 1 | Edge case: if every element is one, you still must delete one, so the answer is n minus one, not n. |
| 08 | 77.0 | 7.9 | Code: budget of one zero | The code is the same sliding window, with a budget of exactly one zero instead of k. Shrink while zeros exceed one. |
| 09 | 88.0 | 7.0 | Code: right minus left | Each valid window contributes right minus left, which is its length minus the deleted element. Track the maximum. |
| 10 | 99.0 | 7.1 | Complexity / recap | Big O of n time, constant extra space. One zero allowed in the window, and always subtract the deletion. |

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
