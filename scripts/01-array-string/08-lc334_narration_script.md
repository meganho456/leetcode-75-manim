# 334. Increasing Triplet Subsequence — Narration Script & Segment Manifest

Video: `lc334_increasing_triplet_subsequence_voiceover.mp4` (110.8s, 1920×1080@30)
Placeholder voice: **Aria** — a clear feminine synthetic voice, used only as a
placeholder. It is **not** an imitation or clone of Megan's voice.
Script: 195 words in 10 segments, written to be spoken (letters and symbols
spelled as they should sound).

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.7 | 6.0 | Title / hook | Increasing Triplet Subsequence. Hidden inside one list of numbers, can three of them climb in order? |
| 02 | 6.9 | 9.8 | Example / rule | Two, one, five, zero, four, six. Find three values in order, each bigger than the last. Neighbours are not required. |
| 03 | 17.0 | 8.5 | Two thresholds | The trick: track only two thresholds. First, the smallest value seen. Second, the smallest possible middle value. |
| 04 | 29.3 | 8.3 | Scan: 2, 1, 5 | Scan left to right. Two sets first. One is smaller, so first drops to one. Five beats first, so second becomes five. |
| 05 | 41.3 | 9.2 | Scan: 0, 4 (threshold confusion) | Zero drops first again. Note: zero came after five, so the thresholds need not form a real pair. Four then lowers second to four. |
| 06 | 51.6 | 6.7 | 6 completes triplet | Now six beats second. That completes a triplet: zero, four, six. The answer is true. |
| 07 | 62.5 | 8.0 | Edge: decreasing / equal | If the list only falls, second never gets set, and the answer is false. Equal values never count: the climb must be strict. |
| 08 | 78.8 | 7.9 | Code: thresholds loop | In Python, start both thresholds at infinity. Each number either lowers first, lowers second, or finishes the job. |
| 09 | 90.9 | 6.2 | Code: strictness | Using less-than-or-equal is what keeps the climb strict, and the else branch returns true at once. |
| 10 | 97.4 | 9.2 | Complexity / recap | One pass, two variables: big O of n time, big O of one space. Keep the two smallest thresholds; anything bigger completes a triplet. |

Placeholder audio for each segment is in `narration_segments_placeholder/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiceover video was
made by delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target; measured −16.2 LUFS integrated, true peak about −1.4 dB),
and copying the silent video stream unchanged.

## Swapping in Megan's voice later

Record each segment above as its own file (`01` … `10`, m4a/wav/mp3), quiet
room, phone a hand's width away, ~0.5s silence at each end, aiming roughly
for the durations above (±1s is fine). Send the 10 files to Muse: we trim,
normalize, place each at its start time (nudging if her pace differs), and
re-mux onto the same video — no re-render of the picture needed. Voice
cloning is not set up and would need Megan's explicit consent first.

## Notes

- Keep this manifest with the video: it is the single source of truth for
  what is said, when, and which file replaces which segment.
- Review-before-publish: nothing here has been uploaded anywhere.

## Kokoro re-voice (Dec 16, 2026) — public-series voice

Evon approved switching the public series from Aria (no documented
commercial-use grant; Aria versions are **private review only — do not
publish**) to **Kokoro (af_heart), a generic synthetic English voice**
(Kokoro-82M, Apache-2.0 weights/code). It is not Megan's voice and not a
clone or imitation of it; Megan did not record this narration.

Public file: `lc334_increasing_triplet_subsequence_voiceover_kokoro.mp4` — same picture stream copied unchanged, narration
regenerated from the exact segment text above at speed 1.0, placed at the
same start times, loudness-normalized (−16 LUFS target, true-peak ceiling
−1.5 dB). Kokoro segments are in `narration_segments_kokoro/` (`01.mp3` …
`10.mp3`); Aria segments remain in `narration_segments_placeholder/`.

| # | Start (s) | Aria duration (s) | Kokoro duration (s) | Speed |
|---|-----------|-------------------|---------------------|-------|
| 01 | 0.7 | 6.0 | 5.81 | 1.0 |
| 02 | 6.9 | 9.8 | 7.3 | 1.0 |
| 03 | 17.0 | 8.5 | 7.25 | 1.0 |
| 04 | 29.3 | 8.3 | 7.55 | 1.0 |
| 05 | 41.3 | 9.2 | 8.89 | 1.0 |
| 06 | 51.6 | 6.7 | 5.52 | 1.0 |
| 07 | 62.5 | 8.0 | 7.82 | 1.0 |
| 08 | 78.8 | 7.9 | 7.3 | 1.0 |
| 09 | 90.9 | 6.2 | 5.51 | 1.0 |
| 10 | 97.4 | 9.2 | 8.62 | 1.0 |

No segment overran its beat window and no speed adjustment was needed;
Kokoro generally runs slightly shorter than Aria, leaving a little more
silence before the next beat. Pronunciation was not verified by ear —
check letter sequences and code terms before publishing.
