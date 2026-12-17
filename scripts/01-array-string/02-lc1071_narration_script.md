# 1071. Greatest Common Divisor of Strings — Narration Script & Segment Manifest

Video: `lc1071_greatest_common_divisor_of_strings_voiceover.mp4` (102.1s, 1920×1080@30).
Placeholder voice: **Aria** — a clear feminine synthetic voice, used only as a
placeholder. It is **not** an imitation or clone of Megan's voice.
Script: 217 words in 10 segments, written to be spoken
(letters and symbols spelled as they should sound).

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.6 | 8.3 | Title / hook | Greatest Common Divisor of Strings. Two strings are built from repeats of one smaller block. Find the largest block that tiles both. |
| 02 | 10.7 | 9.0 | Example | Here, A B A B A B and A B A B are both made by repeating A B. So the answer should be A B. |
| 03 | 21.5 | 7.8 | Intuition: tiling | Think of tiles. If one block tiles both strings, swapping the order of the two strings cannot change the combined result. |
| 04 | 31.1 | 9.4 | Commutativity check | So first check that string one plus string two equals string two plus string one. Here both sides read A B repeated five times. |
| 05 | 42.3 | 8.5 | GCD of lengths | If they commute, the block length is the greatest common divisor of the two lengths. The G C D of six and four is two. |
| 06 | 52.6 | 5.5 | Prefix candidate | Take the first two characters of either string. That gives A B, our candidate block. |
| 07 | 59.9 | 8.8 | Verify tiling | Now verify it. A B repeated three times rebuilds the first string, and twice rebuilds the second. It tiles both perfectly. |
| 08 | 70.5 | 7.7 | Edge case LEET/CODE | But if the concatenations differ, like leet and code, no shared block exists. Return the empty string. |
| 09 | 80.0 | 8.6 | Code | In Python, return empty when the orders disagree. Otherwise slice the prefix whose length is the G C D of the lengths. |
| 10 | 90.3 | 9.3 | Complexity / recap | Comparing the concatenations costs big O of n plus m time and space. Remember: if they commute, take the G C D length prefix. |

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

Public file: `lc1071_greatest_common_divisor_of_strings_voiceover_kokoro.mp4` — same picture stream copied unchanged, narration
regenerated from the exact segment text above at speed 1.0, placed at the
same start times, loudness-normalized (−16 LUFS target, true-peak ceiling
−1.5 dB). Kokoro segments are in `narration_segments_kokoro/` (`01.mp3` …
`10.mp3`); Aria segments remain in `narration_segments_placeholder/`.

| # | Start (s) | Aria duration (s) | Kokoro duration (s) | Speed |
|---|-----------|-------------------|---------------------|-------|
| 01 | 0.6 | 8.3 | 7.94 | 1.0 |
| 02 | 10.7 | 9.0 | 5.77 | 1.0 |
| 03 | 21.5 | 7.8 | 7.5 | 1.0 |
| 04 | 31.1 | 9.4 | 7.72 | 1.0 |
| 05 | 42.3 | 8.5 | 7.18 | 1.0 |
| 06 | 52.6 | 5.5 | 4.69 | 1.0 |
| 07 | 59.9 | 8.8 | 8.12 | 1.0 |
| 08 | 70.5 | 7.7 | 6.34 | 1.0 |
| 09 | 80.0 | 8.6 | 7.59 | 1.0 |
| 10 | 90.3 | 9.3 | 8.86 | 1.0 |

No segment overran its beat window and no speed adjustment was needed;
Kokoro generally runs slightly shorter than Aria, leaving a little more
silence before the next beat. Pronunciation was not verified by ear —
check letter sequences and code terms before publishing.
