# 2462. Total Cost to Hire K Workers — Narration Script & Segment Manifest

Video: `lc2462_total_cost_to_hire_k_workers_voiceover.mp4` (1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 187 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.3 | Title / hook | Total Cost to Hire K Workers. Each round, hire the cheapest among the first few and last few workers. |
| 02 | 7.5 | 6.5 | Example: hire 1, 3, 2 = 6 | Costs three, one, six, two, five, four. Hire three workers, seeing two from each end: total cost six. |
| 03 | 20.9 | 6.9 | Intuition: middle locked, two heaps | Sorting everyone is not allowed: middle workers are locked out until an end opens. So guard each end with a heap. |
| 04 | 28.3 | 6.6 | Setup heaps and pointers i, j | The left heap holds three and one; the right holds five and four. Pointers mark the next worker behind each end. |
| 05 | 36.4 | 7.1 | Rounds 1-2, pointers meet, add 2 once | Hire one, refill with six. Hire three; now the pointers meet, so the middle worker, two, is added exactly once. |
| 06 | 49.2 | 7.5 | Round 3: hire 2, total 6 | Two beats five, so hire two. Total: one plus three plus two equals six. No refill: the pointers have crossed. |
| 07 | 58.5 | 5.3 | Edge: overlap, ties go left | If the windows overlap, never add a worker twice. On a tie, hire from the left first. |
| 08 | 70.9 | 5.7 | Code: heapify both ends | In code, heapify both ends, taking care not to double-count when the windows already overlap. |
| 09 | 79.9 | 5.9 | Code: hire and refill | Each round pops the cheaper heap top, then refills that same side while the pointers have not crossed. |
| 10 | 89.8 | 6.4 | Complexity / recap | Each hire costs log candidates: big O of k log candidates time. Two heaps guard the two ends. |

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
