# 443. String Compression — Narration Script & Segment Manifest

Video: `lc443_string_compression_voiceover.mp4` (107.8s, 1920×1080@30)
Placeholder voice: **Aria** — a clear feminine synthetic voice, used only as a
placeholder. It is **not** an imitation or clone of Megan's voice.
Script: 183 words in 10 segments, written to be spoken (letters and symbols
spelled as they should sound).

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.7 | 6.4 | Title / hook | String Compression. Squeeze repeated letters into a letter plus a count, without using a second list. |
| 02 | 7.4 | 9.2 | Example / rule | Two A's, one B, five C's, three A's become A two, B, C five, A three. Return seven, the new length. |
| 03 | 17.0 | 6.9 | Read/write pointers | Two pointers share one array. Read finds each run; write rewrites the same array from the front. |
| 04 | 24.2 | 6.7 | Runs a×2, b×1 | Read counts two A's, so write stores A, then two. A lone B gets no count at all. |
| 05 | 36.5 | 8.1 | Run c×5 | Five C's become C five. Notice write is still behind read, so nothing unread gets overwritten. |
| 06 | 44.9 | 6.0 | Run a×3, tail ignored | Three A's become A three. The first seven slots are the answer; the leftover tail is ignored. |
| 07 | 57.5 | 6.6 | Edge: twelve a's | Counts can reach double digits. Twelve A's write A, then one, then two: digit by digit. |
| 08 | 75.9 | 6.0 | Code: measure run | In Python, an inner loop measures each run, then we write the character back into the same list. |
| 09 | 84.6 | 6.4 | Code: digits / return | Above one, the count is turned into text, and each digit gets its own slot. Then return write. |
| 10 | 94.0 | 9.4 | Complexity / recap | One pass, no extra array: big O of n time, big O of one extra space. Read runs, write char plus count, return the write position. |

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

Public file: `lc443_string_compression_voiceover_kokoro.mp4` — same picture stream copied unchanged, narration
regenerated from the exact segment text above at speed 1.0, placed at the
same start times, loudness-normalized (−16 LUFS target, true-peak ceiling
−1.5 dB). Kokoro segments are in `narration_segments_kokoro/` (`01.mp3` …
`10.mp3`); Aria segments remain in `narration_segments_placeholder/`.

| # | Start (s) | Aria duration (s) | Kokoro duration (s) | Speed |
|---|-----------|-------------------|---------------------|-------|
| 01 | 0.7 | 6.4 | 5.83 | 1.0 |
| 02 | 7.4 | 9.2 | 6.36 | 1.0 |
| 03 | 17.0 | 6.9 | 5.83 | 1.0 |
| 04 | 24.2 | 6.7 | 5.03 | 1.0 |
| 05 | 36.5 | 8.1 | 6.06 | 1.0 |
| 06 | 44.9 | 6.0 | 5.77 | 1.0 |
| 07 | 57.5 | 6.6 | 5.19 | 1.0 |
| 08 | 75.9 | 6.0 | 5.06 | 1.0 |
| 09 | 84.6 | 6.4 | 5.85 | 1.0 |
| 10 | 94.0 | 9.4 | 9.06 | 1.0 |

No segment overran its beat window and no speed adjustment was needed;
Kokoro generally runs slightly shorter than Aria, leaving a little more
silence before the next beat. Pronunciation was not verified by ear —
check letter sequences and code terms before publishing.
