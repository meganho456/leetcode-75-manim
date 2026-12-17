# 649. Dota2 Senate — Narration Script & Segment Manifest

Video: `lc649_dota2_senate_voiceover.mp4` (101.8s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 195 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB (measured values in the batch
review notes). Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.3 | 7.0 | Title / hook | Dota Two Senate. Radiant and Dire senators take turns banning one opponent each. Which party is left standing? |
| 02 | 7.7 | 6.6 | Example RDD -> Dire | Senate R, D, D. Radiant moves first, yet Dire still wins. The order of the bans is everything here. |
| 03 | 17.8 | 7.2 | Intuition: two index queues | Store each senator's index in their party's queue. The smaller front index acts first and bans the opponent at the other front. |
| 04 | 27.3 | 8.1 | Round 1: R0 bans D1, requeues +n | R zero faces D one. Zero acts first, bans D one, and rejoins for the next round as zero plus n: three. |
| 05 | 38.9 | 6.4 | Round 2: D2 bans R3 | Now D two is ahead of R three. D two bans R three, and Radiant's queue is empty. Dire wins. |
| 06 | 46.8 | 6.6 | Why +n is next round's order | Adding n places the winner behind everyone still waiting this round. That is exactly next round's turn order. |
| 07 | 54.9 | 7.5 | Edge: single party / RD | Edge cases: a single party wins immediately. But with one senator each, Radiant's first move decides the whole game. |
| 08 | 69.2 | 5.9 | Code: build queues | In code, build one queue of indices per party, keeping the original senate order inside each queue. |
| 09 | 79.2 | 6.5 | Code: face-off loop | While both queues are non-empty, pop both fronts. The smaller index bans the other and requeues at plus n. |
| 10 | 87.7 | 6.7 | Complexity / recap | Every round bans one senator: big O of n time and space. Fronts face off; the winner requeues at plus n. |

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
- Problem wording and examples are paraphrased/original.
- Review-before-publish only: nothing has been uploaded or published.
