# 1431. Kids With the Greatest Number of Candies — Narration Script & Segment Manifest

Video: `lc1431_kids_with_the_greatest_number_of_candies_voiceover.mp4` (93.6s, 1920×1080@30).
Placeholder voice: **Aria** — a clear feminine synthetic voice, used only as a
placeholder. It is **not** an imitation or clone of Megan's voice.
Script: 197 words in 10 segments, written to be spoken
(letters and symbols spelled as they should sound).

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.6 | 6.4 | Title / hook | Kids With the Greatest Number of Candies. Each kid gets the same bonus candies. Who can reach the current leader? |
| 02 | 9.0 | 6.2 | Example | We have two, three, five, one, and three candies, with three extra candies for the kid we test. |
| 03 | 17.2 | 6.5 | Find the max | First find the target. The greatest count right now is five, so five is the line every kid must reach. |
| 04 | 25.7 | 6.0 | Test each kid | Now test each kid. Add the three bonus candies, then compare the new total with five. |
| 05 | 33.7 | 8.4 | Kids 1-3 | Kid one reaches exactly five. Kid two reaches six, and kid three, already at five, reaches eight. All three are true. |
| 06 | 44.1 | 9.0 | Kids 4-5 + result | Kid four only reaches four, so that is false. Kid five reaches six, so the result is true, true, true, false, true. |
| 07 | 55.1 | 7.8 | Edge case: equality | Notice the equality case. Reaching the maximum exactly still counts, so the comparison is greater than or equal to. |
| 08 | 64.9 | 7.2 | Code: max once | In Python, compute the maximum once, outside the loop, instead of searching for it again for every kid. |
| 09 | 74.0 | 5.6 | Code: list comprehension | Then a list comprehension adds the bonus to each count and checks it against that maximum. |
| 10 | 81.6 | 8.3 | Complexity / recap | That is one pass: big O of n time, and big O of n for the result list. Beat or match the current max after the bonus. |

Placeholder audio for each segment is in `narration_segments_placeholder/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced video was made by
delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, true peak −1.5 dB), and copying the video stream unchanged.

## Swapping in Megan's voice later

Megan can record each segment above as its own file (`01`, `02`, … `10`; m4a/wav/mp3),
quiet room, phone a hand's width away, ~0.5s silence at each end, roughly the durations
above (±1s is fine). We then trim, loudness-normalize, place each at its start time
(nudging if her pace differs) and re-mux onto the same video — no re-render needed.
No voice cloning without Megan's explicit consent; none was used here.

## Notes

- Keep this manifest with the video: it is the single source of truth for what is
  said, when, and which file replaces which segment.
- Pronunciation of the placeholder take was not verified by ear; check before publishing.

## Kokoro re-voice (Dec 16, 2026) — public-series voice

Evon approved switching the public series from Aria (no documented
commercial-use grant; Aria versions are **private review only — do not
publish**) to **Kokoro (af_heart), a generic synthetic English voice**
(Kokoro-82M, Apache-2.0 weights/code). It is not Megan's voice and not a
clone or imitation of it; Megan did not record this narration.

Public file: `lc1431_kids_with_the_greatest_number_of_candies_voiceover_kokoro.mp4` — same picture stream copied unchanged, narration
regenerated from the exact segment text above at speed 1.0, placed at the
same start times, loudness-normalized (−16 LUFS target, true-peak ceiling
−1.5 dB). Kokoro segments are in `narration_segments_kokoro/` (`01.mp3` …
`10.mp3`); Aria segments remain in `narration_segments_placeholder/`.

| # | Start (s) | Aria duration (s) | Kokoro duration (s) | Speed |
|---|-----------|-------------------|---------------------|-------|
| 01 | 0.6 | 6.4 | 6.61 | 1.0 |
| 02 | 9.0 | 6.2 | 5.6 | 1.0 |
| 03 | 17.2 | 6.5 | 6.22 | 1.0 |
| 04 | 25.7 | 6.0 | 5.17 | 1.0 |
| 05 | 33.7 | 8.4 | 7.52 | 1.0 |
| 06 | 44.1 | 9.0 | 7.43 | 1.0 |
| 07 | 55.1 | 7.8 | 7.42 | 1.0 |
| 08 | 64.9 | 7.2 | 5.9 | 1.0 |
| 09 | 74.0 | 5.6 | 5.07 | 1.0 |
| 10 | 81.6 | 8.3 | 7.59 | 1.0 |

No segment overran its beat window and no speed adjustment was needed;
Kokoro generally runs slightly shorter than Aria, leaving a little more
silence before the next beat. Pronunciation was not verified by ear —
check letter sequences and code terms before publishing.
