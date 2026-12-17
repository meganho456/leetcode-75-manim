# 151. Reverse Words in a String — Narration Script & Segment Manifest

Video: `lc151_reverse_words_in_a_string_voiceover.mp4` (96.8s, 1920×1080@30)
Silent/captioned final: `lc151_reverse_words_in_a_string.mp4`
Placeholder voice: **Aria** — a clear feminine synthetic voice, used only as a
placeholder. It is **not** an imitation or clone of Megan's voice.
Script: 10 segments, written to be spoken (symbols spelled as they sound).
Review-before-publish only — nothing has been uploaded or published.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.6 | 5.9 | Title / hook | Reverse Words in a String: flip the word order, but keep each word spelled exactly the same. |
| 02 | 8.5 | 7.0 | Example / rule | The sky is blue becomes blue is sky the, with one space between words and none at the ends. |
| 03 | 17.0 | 5.4 | Intuition | The idea is three steps: split into words, reverse the list, then join. |
| 04 | 23.2 | 5.6 | Split animation | Split on whitespace: every run of spaces is one cut, and the spaces are simply discarded. |
| 05 | 29.6 | 5.8 | Reverse animation | Now reverse the list, so whole words swap places: blue, is, sky, the. |
| 06 | 35.4 | 5.7 | Join animation | Join with exactly one space between neighbours. No leading, trailing, or double spaces. |
| 07 | 45.6 | 8.5 | Edge case | Edge case: one word buried in padding. Split drops the padding, reversing changes nothing, and join returns just hello. |
| 08 | 63.0 | 6.6 | Code: split() | In Python, split with no argument cuts on any whitespace run and never returns empty strings. |
| 09 | 72.5 | 5.9 | Code: reverse + join | Reverse the list, then join with a single space. Or do it in one line with reversed. |
| 10 | 83.5 | 6.6 | Complexity / recap | Linear time and linear extra space, because split and join allocate. Split, reverse, join. |

Placeholder audio for each segment is in `narration_segments_placeholder/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced video was made
by delaying each segment to its start time, mixing, loudness-normalizing
(two-pass loudnorm, −16 LUFS target; measured −16.1 LUFS integrated,
true peak −1.4 dB, max volume −1.4 dB — no clipping), and copying the
silent video stream unchanged (AAC 160k audio).

## Swapping in Megan's voice later

Record each segment above as its own file (`01`, `02`, … `10`; m4a/wav/mp3),
quiet room, phone about a hand's width from her mouth, ~0.5s silence at each
end, aiming roughly for the durations above (±1s is fine). Then trim,
loudness-normalize, place each segment at its start time (nudging if her pace
differs), and re-mux onto the same silent video — no re-render needed.
Voice cloning would need Megan's explicit consent and is not set up.

## Notes

- Example shown: `s = "  the sky   is blue "` (dots mark spaces on screen)
  → `"blue is sky the"`. Edge case: `"  hello  "` → `"hello"`, plus
  `"a   good   example"` → `"example good a"` noted on screen.
- Solution shown: `words = s.split(); words.reverse(); return " ".join(words)`,
  with one-liner `" ".join(reversed(s.split()))`. O(n) time, O(n) extra space
  (split/join allocate) — stated honestly on screen.
- Unit tests run before rendering (all pass): `"  the sky   is blue "` →
  `"blue is sky the"`; `"  hello world  "` → `"world hello"`;
  `"a good   example"` → `"example good a"`; `"  hello  "` → `"hello"`;
  `"one"` → `"one"`.

## Kokoro re-voice (Dec 16, 2026) — public-series voice

Evon approved switching the public series from Aria (no documented
commercial-use grant; Aria versions are **private review only — do not
publish**) to **Kokoro (af_heart), a generic synthetic English voice**
(Kokoro-82M, Apache-2.0 weights/code). It is not Megan's voice and not a
clone or imitation of it; Megan did not record this narration.

Public file: `lc151_reverse_words_in_a_string_voiceover_kokoro.mp4` — same picture stream copied unchanged, narration
regenerated from the exact segment text above at speed 1.0, placed at the
same start times, loudness-normalized (−16 LUFS target, true-peak ceiling
−1.5 dB). Kokoro segments are in `narration_segments_kokoro/` (`01.mp3` …
`10.mp3`); Aria segments remain in `narration_segments_placeholder/`.

| # | Start (s) | Aria duration (s) | Kokoro duration (s) | Speed |
|---|-----------|-------------------|---------------------|-------|
| 01 | 0.6 | 5.9 | 5.34 | 1.0 |
| 02 | 8.5 | 7.0 | 5.36 | 1.0 |
| 03 | 17.0 | 5.4 | 4.42 | 1.0 |
| 04 | 23.2 | 5.6 | 5.59 | 1.0 |
| 05 | 29.6 | 5.8 | 4.34 | 1.0 |
| 06 | 35.4 | 5.7 | 5.5 | 1.0 |
| 07 | 45.6 | 8.5 | 7.82 | 1.0 |
| 08 | 63.0 | 6.6 | 5.92 | 1.0 |
| 09 | 72.5 | 5.9 | 5.33 | 1.0 |
| 10 | 83.5 | 6.6 | 5.74 | 1.0 |

No segment overran its beat window and no speed adjustment was needed;
Kokoro generally runs slightly shorter than Aria, leaving a little more
silence before the next beat. Pronunciation was not verified by ear —
check letter sequences and code terms before publishing.
