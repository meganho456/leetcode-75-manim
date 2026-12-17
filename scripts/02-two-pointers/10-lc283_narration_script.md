# 283. Move Zeroes — Narration Script & Segment Manifest

Video: `lc283_move_zeroes_voiceover.mp4` (101.7s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 227 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1 dB (measured values in the batch
review notes). Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Target duration (s) | Beat | Exact spoken text |
|---|-----------|---------------------|------|-------------------|
| 01 | 0.4 | 4.5 | Title / hook | Move Zeroes. Send every zero to the back, and keep everything else in order. |
| 02 | 5.6 | 10.4 | Example + rule | Zero, four, zero, one, nine becomes four, one, nine, zero, zero. We edit the same list, in place, and the non-zero values never overtake each other. |
| 03 | 16.2 | 6.5 | Intuition: read/write | Use two pointers. Read scans every value, while write marks the next free slot where a keeper should land. |
| 04 | 24.5 | 8.9 | First zero, four, second zero | The first zero is skipped, so write stays put. Four is copied into slot zero. The next zero is skipped too; write still waits at slot one. |
| 05 | 36.2 | 8.8 | One and nine land | One travels down beside the four, then nine lands in slot two. Read has finished, and the keepers kept their original order: four, one, nine. |
| 06 | 48.4 | 4.9 | Zero fill | Now fill every remaining slot, from write to the end, with zeros. The list is done. |
| 07 | 56.0 | 11.6 | Edge cases: all / no zeros | Edge cases behave. All zeros: nothing is written, then the fill loop rewrites zeros. No zeros: write keeps up with read, every copy lands on itself, and the fill loop never runs. |
| 08 | 70.0 | 8.3 | Code: copy loop | In code, write starts at zero. Read walks the list once, copying each non-zero value into the write slot and stepping write forward. |
| 09 | 79.8 | 6.4 | Code: safety + fill | Copying over old slots is safe because read has already passed them. A short second loop zeroes the tail. |
| 10 | 89.5 | 8.3 | Complexity / recap | One scan plus the fill is big O of n time, with big O of one extra space. Copy the keepers forward; zeros fill the tail. |

Audio for each segment is in `narration_segments_kokoro/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced final was
made by delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, true-peak ceiling −1.5 dB), and copying the rendered video
stream unchanged (AAC audio).

## Regenerating narration later

The numbered segments and this manifest are kept so the narration can be
regenerated with the same (or another) synthetic voice engine if needed:
synthesize
each segment above as its own file named `01`, `02`, … `10`, aiming roughly
for the target durations above (±1 second is fine), then loudness-normalize,
place each at its start time, and re-mux onto the same video — the picture
does not need to be re-rendered. No voice cloning is set up or used.
Synthetic-voice disclosure should accompany any published video.

## Notes

- Keep this manifest with the video: it is the single source of truth for
  what is said, when, and which file replaces which segment.
- Sync is beat-level: a segment may start a second or so before or after
  the exact visual it describes; on-screen captions carry the exact beat.
- Review-before-publish only: nothing has been uploaded or published.
