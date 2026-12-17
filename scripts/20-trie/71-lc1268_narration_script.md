# 1268. Search Suggestions System — Narration Script & Segment Manifest

Video: `lc1268_search_suggestions_system_voiceover.mp4` (97.1s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 187 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.6 | Title / hook | Search Suggestions System. As the user types, suggest up to three product names starting with the typed prefix. |
| 02 | 7.8 | 7.0 | Example typing b-e-s narrows | Our products: banana, beacon, berry, best, and beta. Typing b, e, s should narrow the suggestions each step. |
| 03 | 16.0 | 6.2 | Intuition: sort, node remembers top 3 | Sort the products first. Then build a trie, and let each node remember the first three words passing through it. |
| 04 | 24.1 | 6.2 | Build: insert sorted, cap 3, beta excluded | Insert in sorted order, appending each word to the nodes along its path, but cap every list at three. |
| 05 | 34.5 | 7.1 | Type b: banana/beacon/berry | Type b: the b node already holds banana, beacon, berry. Those are the three lexicographically smallest matches. |
| 06 | 42.3 | 6.5 | Type be: beacon/berry/best | Type e: move to the b-e node. Its list is beacon, berry, best. Beta just misses the top three. |
| 07 | 50.0 | 6.4 | Type bes: best; missing branch empty | Type s: only best remains. Fewer than three is fine, and a missing branch means empty lists from then on. |
| 08 | 61.0 | 5.8 | Code: sort and store top-three | In code, sort, then insert every product, storing it at each node only while that list has room. |
| 09 | 72.2 | 6.5 | Code: walk prefix, collect lists | Then walk the typed prefix one letter at a time, collecting each node's list, or empty once the path breaks. |
| 10 | 80.4 | 6.7 | Complexity / recap | Building costs total product length; each keystroke is one step. Space is the trie plus its short lists. |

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
