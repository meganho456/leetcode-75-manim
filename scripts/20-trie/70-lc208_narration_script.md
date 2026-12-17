# 208. Implement Trie (Prefix Tree) — Narration Script & Segment Manifest

Video: `lc208_implement_trie_voiceover.mp4` (99.7s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 191 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.9 | Title / hook | Implement Trie, a prefix tree. Store words so we can insert them, search whole words, and test prefixes fast. |
| 02 | 7.7 | 6.0 | Example cat/car/care, search vs prefix | We will insert cat, car, and care. Then search for cat and ca, and ask whether ca is a prefix. |
| 03 | 15.6 | 6.5 | Intuition: shared beginnings, end rings | A trie shares common beginnings. Each node holds one letter step, and children branch where words diverge. |
| 04 | 23.5 | 6.3 | Insert cat grows c-a-t | Inserting cat grows a fresh path from the root: c, then a, then t. Mark t as the end of a word. |
| 05 | 34.8 | 7.6 | Insert car/care reuse and branch | Insert car reuses c and a, then branches to r. Care extends r to e. End markers record complete words. |
| 06 | 45.7 | 6.7 | search cat true, search ca false | Search cat follows the path and finds an end marker: true. Search ca reaches a node, but no marker: false. |
| 07 | 56.1 | 8.4 | startsWith ca true, cap missing, reinsert | Starts-with ca only needs the path to exist: true. A missing branch, like cap, fails immediately. Reinserting changes nothing. |
| 08 | 64.8 | 7.1 | Code: children dict, insert | In code, each node is a dictionary of children plus an end flag. Insert walks down, creating nodes as needed. |
| 09 | 75.1 | 7.0 | Code: shared walk, search vs startsWith | Search and starts-with share one walk. Starts-with returns whether the walk finished; search also checks the end flag. |
| 10 | 83.1 | 6.4 | Complexity / recap | Each operation costs time proportional to the word length. Space grows with the total stored characters. |

Audio for each segment is in `narration_segments_kokoro/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced final was
made by delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, true-peak ceiling −1.5 dB), and copying the rendered video
stream unchanged (AAC 160k audio).

## Regenerating narration later

The numbered segments and this manifest are kept so the narration can be
regenerated with the same (or another) synthetic voice engine if needed:
synthesize each segment above as its own file named `01`, `02`, … `10`,
aiming roughly for the durations above (±1 second is fine), then
loudness-normalize, place each at its start time, and re-mux onto the same
video — the picture does not need to be re-rendered. No voice cloning is
set up or used. Synthetic-voice disclosure should accompany any published
video.

## Notes

- Keep this manifest with the video: it is the single source of truth for
  what is said, when, and which file replaces which segment.
- Sync is beat-level: a segment may start a second or so before or after
  the exact visual it describes; on-screen captions carry the exact beat.
- Problem statement is paraphrased in our own words; examples and code are
  our own.
- Review-before-publish only: nothing has been uploaded or published.
