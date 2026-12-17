# 1456. Maximum Number of Vowels in a Substring of Given Length — Narration Script & Segment Manifest

Video: `lc1456_maximum_number_of_vowels_voiceover.mp4` (99.7s, 1920×1080@30)
Narration: **generic synthetic English voice (Kokoro `af_heart`)** — a
synthetic voice, not Megan's voice and not a clone of anyone. Disclosure
for publishing: "Narration is a generic synthetic English voice."
Script: 177 words in 10 segments, written to be spoken (letters and
symbols spelled as they should sound).

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.7 | 6.0 | Title / hook | Maximum Number of Vowels in a Substring of Given Length. How many vowels can a window of length k catch? |
| 02 | 7.0 | 5.9 | Example / rule | The word education, with k equals four. The best substring holds three vowels. Which one is it? |
| 03 | 17.5 | 5.2 | Vowels + window | Green letters are vowels: a, e, i, o, u. Count them inside the window, then slide. |
| 04 | 22.6 | 5.4 | First window educ | First window, e-d-u-c: e and u make a count of two. That is the best so far. |
| 05 | 28.2 | 6.6 | Slides 1-3: count holds | Slide: e leaves, a enters, still two. Then consonants swap, and u swaps for i. The count holds at two. |
| 06 | 39.9 | 4.7 | Slide 4: atio, best 3 | Now c leaves and o enters. A-t-i-o has three vowels: a new best. |
| 07 | 45.0 | 5.5 | Slide 5 + answer | Last slide: a leaves, n enters, back to two. The best stays three, and that is the answer. |
| 08 | 53.5 | 6.9 | Edge: all / no vowels | All vowels means every window is full. No vowels means the count stays zero. The same slide handles both. |
| 09 | 71.0 | 6.1 | Code: boolean slide | In Python, booleans act as one and zero: add entering, subtract leaving, and track the best count. |
| 10 | 85.8 | 7.3 | Complexity / recap | One pass, two counters: big O of n time, big O of one space. Vowels entering add; vowels leaving subtract. |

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
