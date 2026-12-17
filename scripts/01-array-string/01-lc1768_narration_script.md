# 1768. Merge Strings Alternately — Narration Script & Segment Manifest

Video: `lc1768_merge_strings_alternately_v3_voiceover.mp4` (94.9s, 1920×1080@30)
Published narration: **Kokoro (af_heart)**, a generic synthetic English voice
(Apache-2.0). It is **not** Megan's voice and not a clone or imitation of it.
(An earlier private review cut used a placeholder voice; it was never published.)
Script: 183 words in 10 segments, written to be spoken (letters and symbols
spelled as they should sound).

## Segments

| # | Start (s) | Target duration (s) | Beat | Exact spoken text |
|---|-----------|---------------------|------|-------------------|
| 01 | 0.6 | 8.2 | Title / example | Merge Strings Alternately: two words go in, one interleaved word comes out. A, then P, then B, then Q. |
| 02 | 9.4 | 4.7 | The rule | Alternate letters, starting with word one, then append any leftover. |
| 03 | 14.7 | 6.0 | Two pointers | Keep one pointer in each word, I and J, and copy the pointed letter each turn. |
| 04 | 23.2 | 8.2 | Main merge, first half | Now the letters fly into place, one from each word in turn: A, P, B, and Q, building A P B Q. |
| 05 | 34.4 | 8.4 | Main merge, finish | Finally, C, then R. Every letter is used exactly once, in alternating order: A P B Q C R. |
| 06 | 45.4 | 6.0 | Edge case setup | What if the lengths differ? A B runs out first, while P Q R S still has letters left. |
| 07 | 54.8 | 8.7 | Leftover tail | Append the leftover tail exactly as it is: R, then S. No padding, no gaps: A P B Q R S. |
| 08 | 65.0 | 10.2 | Code: zip_longest | In Python, zip longest pairs the letters. Fill value equals empty string lets the longer word continue, and A plus B preserves the order. |
| 09 | 76.0 | 3.2 | Code: join | Then join the pieces into the merged string. |
| 10 | 82.4 | 8.3 | Complexity / recap | Each character is visited once, so time and extra space are both big O of n plus m. Interleave the pair, then append the tail. |

Placeholder audio for each segment is in `narration_segments_placeholder/`
as `01.mp3` … `10.mp3`, matching the numbers above. The v3 video was made by
delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, peak −1.4 dB), and copying the v2 video stream unchanged.

## Swapping in Megan's voice later — is it hard?

No. That is exactly why the narration is split into numbered segments
instead of one long track. There are two routes:

### Route 1 (recommended): Megan records the segments herself

The easiest and most authentic option — it is really her voice, no consent
or service questions, and it scales to all 75 videos with a consistent sound.

1. Megan records each segment above as its own file on her phone
   (Voice Memos or similar), named `01`, `02`, … `10` (m4a, wav, or mp3
   are all fine).
2. Recording tips: quiet room, phone about a hand's width from her mouth,
   one segment per take, leave about half a second of silence at the start
   and end of each take. Aim roughly for the target durations (±1 second
   is fine — exact timing is not required).
3. Send the 10 files to Muse. We trim the silence, loudness-normalize,
   place each segment at its start time above (nudging starts if her pace
   differs), and re-mux onto the same video. That is a few minutes of work,
   and the picture does not need to be re-rendered.

### Route 2: Voice cloning (not set up)

A cloning service could synthesize new narration in a voice modeled on
Megan's, but only with **Megan's explicit consent**, a clean voice sample
from her, and a paid cloning service account. Quality and pronunciation of
code terms vary, cloned-voice use usually needs disclosure, and it is
still not literally her recording. We have not set this up and would not
do so without her clear go-ahead. Route 1 is simpler and sounds better.

## Notes

- If Megan's pace is slower or faster, we adjust segment start times within
  each beat's window first; the animation beats are fixed, so a segment
  should not run more than about a second past its target duration.
- Keep this manifest with the video: it is the single source of truth for
  what is said, when, and which file replaces which segment.

## Kokoro re-voice (Dec 16, 2026) — public-series voice

Evon approved switching the public series from Aria (no documented
commercial-use grant; Aria versions are **private review only — do not
publish**) to **Kokoro (af_heart), a generic synthetic English voice**
(Kokoro-82M, Apache-2.0 weights/code). It is not Megan's voice and not a
clone or imitation of it; Megan did not record this narration.

Public file: `lc1768_merge_strings_alternately_v4_kokoro.mp4` — same picture stream copied unchanged, narration
regenerated from the exact segment text above at speed 1.0, placed at the
same start times, loudness-normalized (−16 LUFS target, true-peak ceiling
−1.5 dB). Kokoro segments are in `narration_segments_kokoro/` (`01.mp3` …
`10.mp3`); Aria segments remain in `narration_segments_placeholder/`.

| # | Start (s) | Aria duration (s) | Kokoro duration (s) | Speed |
|---|-----------|-------------------|---------------------|-------|
| 01 | 0.6 | 8.2 | 6.74 | 1.0 |
| 02 | 9.4 | 4.7 | 3.81 | 1.0 |
| 03 | 14.7 | 6.0 | 4.85 | 1.0 |
| 04 | 23.2 | 8.2 | 6.75 | 1.0 |
| 05 | 34.4 | 8.4 | 6.79 | 1.0 |
| 06 | 45.4 | 6.0 | 5.4 | 1.0 |
| 07 | 54.8 | 8.7 | 6.81 | 1.0 |
| 08 | 65.0 | 10.2 | 8.61 | 1.0 |
| 09 | 76.0 | 3.2 | 2.17 | 1.0 |
| 10 | 82.4 | 8.3 | 8.1 | 1.0 |

No segment overran its beat window and no speed adjustment was needed;
Kokoro generally runs slightly shorter than Aria, leaving a little more
silence before the next beat. Pronunciation was not verified by ear —
check letter sequences and code terms before publishing.
