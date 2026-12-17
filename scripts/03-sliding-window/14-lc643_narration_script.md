# 643. Maximum Average Subarray I — Narration Script & Segment Manifest

Video: `lc643_maximum_average_subarray_i_voiceover.mp4` (98.3s, 1920×1080@30)
Narration: **generic synthetic English voice (Kokoro `af_heart`)** — a
synthetic voice, not Megan's voice and not a clone of anyone. Disclosure
for publishing: "Narration is a generic synthetic English voice."
Script: 175 words in 10 segments, written to be spoken (letters and
symbols spelled as they should sound).

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.7 | 5.0 | Title / hook | Maximum Average Subarray One. Which block of k neighbours has the highest average? |
| 02 | 7.0 | 7.1 | Example / rule | Six, twelve, three, nine, fifteen, zero, with k equals three. The best average is nine. Which block gives it? |
| 03 | 16.0 | 6.5 | Compare sums, slide | Every window has the same length, so compare sums instead of averages. Slide the window and update its sum. |
| 04 | 22.8 | 6.1 | First window | First window: six plus twelve plus three is twenty-one, average seven. That is the best so far. |
| 05 | 28.4 | 6.2 | Slide 1: sum 24 | Slide: six leaves, nine enters. Twenty-one minus six plus nine is twenty-four, a new best. |
| 06 | 34.8 | 5.2 | Slide 2: sum 27 | Slide again: twelve leaves, fifteen enters. The sum is twenty-seven, average nine. |
| 07 | 40.5 | 6.9 | Slide 3 + answer | Last slide: three leaves, zero enters, sum twenty-four. The best stays twenty-seven, so the answer is nine. |
| 08 | 50.0 | 6.9 | Edge: negatives / k = n | All negative? Start the best from the first window, never from zero. And if k equals n, there is one window only. |
| 09 | 69.8 | 5.9 | Code: the slide line | In Python, sum the first window, then each step adds the entering value and subtracts the leaving one. |
| 10 | 84.5 | 7.4 | Complexity / recap | One pass, two variables: big O of n time, big O of one space. Slide the window; update the sum, never recount it. |

Audio for each segment is in `narration_segments_kokoro/` as
`01.mp3` … `10.mp3`, matching the numbers above (Kokoro `af_heart`,
speed 1.0, lang en-us). The voiceover video was made by delaying each
segment to its start time, mixing, loudness-normalizing (−16 LUFS
target, true peak ≤ −1 dB), and copying the silent video stream
unchanged. On-screen captions carry the same beats, so the video also
teaches silently.

## Regenerating narration

Keep this manifest with the video: it is the single source of truth for
what is said, when, and which file holds which segment. To re-voice,
regenerate each segment from the exact text above (aiming roughly for
the durations shown), place each at its start time, loudness-normalize
to about −16 LUFS with true peak ≤ −1 dB, and re-mux onto the same
picture — no re-render of the animation needed.

## Notes

- Review-before-publish: nothing here has been uploaded anywhere.
