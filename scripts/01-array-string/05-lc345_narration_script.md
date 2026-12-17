# 345. Reverse Vowels of a String — Narration Script & Segment Manifest

Video: `lc345_reverse_vowels_of_a_string_voiceover.mp4` (109.6s, 1920×1080@30)
Placeholder voice: **Aria** — a clear feminine synthetic voice, used only as a
placeholder. It is **not** an imitation or clone of Megan's voice.
Script: 10 segments, written to be spoken (letters spelled as they should
sound). Mixed loudness-normalized to about −16 LUFS
(measured −16.5 LUFS integrated, true peak −1.1 dB, no clipping).

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.6 | 7.2 | Title / hook | Reverse Vowels of a String. Only the vowels trade places; every consonant stays exactly where it is. |
| 02 | 8.3 | 10.4 | Example | Education becomes O, D, I, C, A, T, U, E, N. Its vowels return in reverse order, while the consonants never move. |
| 03 | 19.2 | 6.8 | Intuition | Use two pointers, one at each end. Skip consonants, and whenever both pointers sit on vowels, swap them. |
| 04 | 26.5 | 8.2 | First swap (e ↔ o) | Left finds E immediately. From the right, N is a consonant, so skip it; O is a vowel. Swap E and O. |
| 05 | 35.2 | 7.8 | Second swap (u ↔ i) | Step inward. D is skipped, left lands on U, and right is already on I. Swap U and I as well. |
| 06 | 43.5 | 6.4 | Pointers meet | C and T are consonants, so both pointers skip them and meet on the middle vowel A, which stays put. |
| 07 | 54.5 | 8.1 | Edge case: no vowels | If a word has no vowels, like rhythm, the pointers simply meet and the string returns unchanged. Uppercase vowels count too. |
| 08 | 71.5 | 7.8 | Code: list + vowel set | In Python, turn the string into a list, since strings cannot be changed in place, and keep both vowel cases in a set. |
| 09 | 82.0 | 7.8 | Code: skip loops + swap | Inner loops skip consonants from each side. Then one tuple swap trades the vowels, and both pointers step inward. |
| 10 | 94.0 | 10.6 | Complexity / recap | Each pointer only moves inward, so time is big O of n, with big O of n space for the list. Swap vowels from the outside in; consonants never move. |

Placeholder audio for each segment is in `narration_segments_placeholder/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced final was
made by delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, true-peak ceiling −1.5 dB), and copying the rendered video
stream unchanged (AAC audio).

## Swapping in Megan's voice later

Record each segment above as its own file named `01`, `02`, … `10`
(m4a/wav/mp3 all fine), in a quiet room, phone about a hand's width away,
about half a second of silence at each end, aiming roughly for the durations
above (±1 second is fine). The recordings can then be trimmed,
loudness-normalized, placed at the start times above, and re-muxed onto the
same video — the picture does not need to be re-rendered. No voice cloning
is set up or used; that would need Megan's explicit consent first.

## Notes

- Keep this manifest with the video: it is the single source of truth for
  what is said, when, and which file replaces which segment.
- Review-before-publish only: nothing has been uploaded or published.

## Kokoro re-voice (Dec 16, 2026) — public-series voice

Evon approved switching the public series from Aria (no documented
commercial-use grant; Aria versions are **private review only — do not
publish**) to **Kokoro (af_heart), a generic synthetic English voice**
(Kokoro-82M, Apache-2.0 weights/code). It is not Megan's voice and not a
clone or imitation of it; Megan did not record this narration.

Public file: `lc345_reverse_vowels_of_a_string_voiceover_kokoro.mp4` — same picture stream copied unchanged, narration
regenerated from the exact segment text above at speed 1.0, placed at the
same start times, loudness-normalized (−16 LUFS target, true-peak ceiling
−1.5 dB). Kokoro segments are in `narration_segments_kokoro/` (`01.mp3` …
`10.mp3`); Aria segments remain in `narration_segments_placeholder/`.

| # | Start (s) | Aria duration (s) | Kokoro duration (s) | Speed |
|---|-----------|-------------------|---------------------|-------|
| 01 | 0.6 | 7.2 | 6.48 | 1.0 |
| 02 | 8.3 | 10.4 | 8.16 | 1.0 |
| 03 | 19.2 | 6.8 | 6.26 | 1.0 |
| 04 | 26.5 | 8.2 | 6.51 | 1.0 |
| 05 | 35.2 | 7.8 | 6.24 | 1.0 |
| 06 | 43.5 | 6.4 | 6.22 | 1.0 |
| 07 | 54.5 | 8.1 | 7.59 | 1.0 |
| 08 | 71.5 | 7.8 | 7.08 | 1.0 |
| 09 | 82.0 | 7.8 | 6.6 | 1.0 |
| 10 | 94.0 | 10.6 | 9.96 | 1.0 |

No segment overran its beat window and no speed adjustment was needed;
Kokoro generally runs slightly shorter than Aria, leaving a little more
silence before the next beat. Pronunciation was not verified by ear —
check letter sequences and code terms before publishing.
