# 605. Can Place Flowers — Narration Script & Segment Manifest

Video: `lc605_can_place_flowers_voiceover.mp4` (107.9s, 1920×1080@30)
Placeholder voice: **Aria** — a clear feminine synthetic voice, used only as a
placeholder. It is **not** an imitation or clone of Megan's voice.
Script: 10 segments, written to be spoken (numbers and symbols spelled as
they should sound). Mixed loudness-normalized to about −16 LUFS
(measured −16.4 LUFS integrated, true peak −1.3 dB, no clipping).

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.6 | 7.7 | Title / hook | Can Place Flowers. New flowers need breathing room: no two flowers may sit side by side. Can we add n new ones? |
| 02 | 8.8 | 9.1 | Example / rule | Here the bed is one, zero, zero, zero, one, and n is one. The middle plot looks promising. Let's scan and check. |
| 03 | 18.4 | 8.4 | Intuition | Walk left to right, checking both neighbours of every plot. Planting greedily, as soon as a plot is safe, can never hurt. |
| 04 | 27.3 | 6.1 | Blocked plots | The first plot is occupied. The second is empty, but its left neighbour has a flower, so it is blocked. |
| 05 | 33.9 | 8.0 | Plant in the middle | The middle plot is empty, with empty neighbours on both sides. Plant here, and its neighbours become blocked. That is our one flower. |
| 06 | 42.4 | 6.7 | Edge case setup | Now the edge case: the ends of the bed have only one neighbour. A missing neighbour counts as empty. |
| 07 | 53.5 | 8.4 | Plant both ends | So we can plant at both ends of zero, zero, one, zero, zero, while the middle plots stay blocked. Two flowers, answer true. |
| 08 | 72.0 | 7.7 | Code: neighbour checks | In Python, the neighbour checks handle the ends: index zero has no left plot, and the last index has no right plot. |
| 09 | 83.0 | 7.7 | Code: plant / early exit | When a plot and both neighbours are empty, mark it one, count it, and return true as soon as we reach n. |
| 10 | 93.0 | 9.8 | Complexity / recap | One pass means big O of n time and constant extra space, though the input is updated in place. Plant greedily whenever both neighbours are empty. |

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

Public file: `lc605_can_place_flowers_voiceover_kokoro.mp4` — same picture stream copied unchanged, narration
regenerated from the exact segment text above at speed 1.0, placed at the
same start times, loudness-normalized (−16 LUFS target, true-peak ceiling
−1.5 dB). Kokoro segments are in `narration_segments_kokoro/` (`01.mp3` …
`10.mp3`); Aria segments remain in `narration_segments_placeholder/`.

| # | Start (s) | Aria duration (s) | Kokoro duration (s) | Speed |
|---|-----------|-------------------|---------------------|-------|
| 01 | 0.6 | 7.7 | 7.11 | 1.0 |
| 02 | 8.8 | 9.1 | 7.25 | 1.0 |
| 03 | 18.4 | 8.4 | 6.94 | 1.0 |
| 04 | 27.3 | 6.1 | 6.18 | 1.0 |
| 05 | 33.9 | 8.0 | 7.49 | 1.0 |
| 06 | 42.4 | 6.7 | 5.61 | 1.0 |
| 07 | 53.5 | 8.4 | 7.67 | 1.0 |
| 08 | 72.0 | 7.7 | 7.27 | 1.0 |
| 09 | 83.0 | 7.7 | 5.9 | 1.0 |
| 10 | 93.0 | 9.8 | 9.6 | 1.0 |

No segment overran its beat window and no speed adjustment was needed;
Kokoro generally runs slightly shorter than Aria, leaving a little more
silence before the next beat. Pronunciation was not verified by ear —
check letter sequences and code terms before publishing.
