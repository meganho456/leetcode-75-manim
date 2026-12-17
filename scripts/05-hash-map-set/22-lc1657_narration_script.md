# 1657. Determine if Two Strings Are Close — Narration Script & Segment Manifest

Video: `lc1657_determine_if_two_strings_are_close_voiceover.mp4` (1920×1080@30).
Narration: **generic synthetic English voice (Kokoro af_heart)** — not Megan's
voice, not a clone of any real person, and not a stand-in for re-recording.
Script: 210 words in 10 segments, written to be spoken
(letters and symbols spelled as they should sound). Speed 1.0; segment starts
re-timed within each beat window for Kokoro's pace.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.95 | 6.6 | Title / hook | Determine if Two Strings Are Close. Two words are close if swaps and letter relabeling can turn one into the other. |
| 02 | 11.73 | 6.9 | Example aabbc vs bccaa | Take A A B B C and B C C A A. They look quite different, but we will see they are close, so the answer is true. |
| 03 | 22.74 | 8.0 | The two moves | Swapping letters only reorders them. Relabeling trades the identities of two letters everywhere, so their counts trade places too. |
| 04 | 33.74 | 7.3 | Checks 1-2: length + letter set | That gives three checks. First, the lengths must match. Second, both words must use exactly the same set of letters. |
| 05 | 44.96 | 7.5 | Check 3: count frequencies | Third, count each letter. In word one, A and B appear twice and C once. In word two, A and C appear twice and B once. |
| 06 | 56.37 | 7.7 | Sort counts [1,2,2] | Now sort those counts. Both sides give one, two, two. The frequency pattern matches, even though B and C traded counts. |
| 07 | 67.52 | 8.7 | Edge cases: wrong pattern / new letter | Same letters alone are not enough: counts three, one, one cannot match two, two, one. And a letter in only one word can never be created. |
| 08 | 80.08 | 5.0 | Code: length, counters, sets | In Python, reject different lengths, build two counters, and reject different letter sets. |
| 09 | 88.93 | 5.3 | Code: sorted values | Then compare the sorted counter values. Equal frequency patterns mean the words are close. |
| 10 | 97.73 | 7.7 | Complexity / recap | Counting is linear, and with at most twenty six letters, the extra space is constant. Same length, same letters, same count pattern. |

Narration audio for each segment is in `narration_segments_kokoro/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced video was made by
delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, true peak −1.5 dB), and copying the video stream unchanged.

## Regenerating narration later

Segments are kept numbered with exact text and start times above so narration
can be regenerated (e.g. with another commercially-licensed engine) and re-muxed
onto the same video — no re-render needed.

## Notes

- Keep this manifest with the video: it is the single source of truth for what is
  said, when, and which file replaces which segment.
- Pronunciation of the synthetic narration was not verified by ear; check before publishing.
- Disclosure for publishing: narration is a generic synthetic English voice
  (Kokoro af_heart).
