# 1679. Max Number of K-Sum Pairs — Narration Script & Segment Manifest

Video: `lc1679_max_number_of_k_sum_pairs_voiceover.mp4` (102.3s, 1920×1080@30)
Narration: **generic synthetic English voice (Kokoro `af_heart`)** — a
synthetic voice, not Megan's voice and not a clone of anyone. Disclosure
for publishing: "Narration is a generic synthetic English voice."
Script: 192 words in 10 segments, written to be spoken (letters and
symbols spelled as they should sound).

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.7 | 4.9 | Title / hook | Max Number of K-Sum Pairs. How many pairs can you remove that each add up to k? |
| 02 | 7.0 | 7.4 | Example / rule | One, two, three, four, with k equals five. Each number is used once, and we maximise the pairs. The answer is two. |
| 03 | 17.0 | 6.5 | Complement hashmap | For each x, only k minus x can partner it. Store unmatched numbers in a hashmap of waiting counts. |
| 04 | 25.5 | 5.8 | Scan: 1 and 2 wait | One needs four, nobody waits, so one starts waiting. Two needs three, so two waits beside it. |
| 05 | 36.0 | 6.6 | Scan: two pairs form | Three needs two, and two is waiting: pair formed. Four needs one: second pair. The waiting room is empty. |
| 06 | 48.0 | 6.5 | Edge: x = k/2 | Edge case: k equals six, and every value is three. A three needs another three; it cannot pair with itself. |
| 07 | 58.0 | 5.6 | Edge: leftover third 3 | The first three waits, the second pairs, the third is left over. Counts matter, not just presence. |
| 08 | 69.0 | 6.9 | Code: waiting counts | In Python, a dictionary counts the waiting values. If the complement is waiting, spend one copy and count the pair. |
| 09 | 78.0 | 6.7 | Code: store / alternative | Otherwise, x itself joins the waiting counts. Sorting plus two pointers also works, just a little slower. |
| 10 | 88.5 | 7.3 | Complexity / recap | One pass: big O of n time, big O of n space. For each x, look for k minus x among the waiting numbers. |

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
