# 933. Number of Recent Calls — Narration Script & Segment Manifest

Video: `lc933_number_of_recent_calls_voiceover.mp4` (108.3s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 209 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB (measured values in the batch
review notes). Pronunciation was not verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.3 | 7.6 | Title / hook | Number of Recent Calls. Every ping asks: how many calls arrived in the last three thousand milliseconds, including itself? |
| 02 | 8.3 | 7.9 | Example pings and answers | Pings at five hundred, fifteen hundred, three thousand, thirty-five oh one, and sixty-five oh one return one, two, three, three, two. |
| 03 | 18.6 | 5.8 | Intuition: queue = window | Keep a queue of the pings still inside the window. The front is the oldest; new pings join the back. |
| 04 | 25.1 | 6.8 | First three pings | The first three pings all fit inside the window, so the queue grows to three and the answer climbs: one, two, three. |
| 05 | 37.2 | 7.9 | Ping 3501 expires 500 | At thirty-five oh one, the window starts at five hundred and one. The ping at five hundred has expired, so pop it from the front. |
| 06 | 45.9 | 9.5 | Ping 6501, boundary stays | At sixty-five oh one, fifteen hundred and three thousand expire too. But thirty-five oh one sits exactly on the boundary, so it stays. Return two. |
| 07 | 61.4 | 7.5 | Edge: exactly 3000 vs 3001 | Boundary check: a ping exactly three thousand milliseconds old still counts. One millisecond older, and it has expired. |
| 08 | 75.7 | 5.7 | Code: deque + append | In code, a deque gives fast pops from the front. Append each new ping at the back as it arrives. |
| 09 | 85.7 | 5.9 | Code: expire loop + return | While the front is strictly older than t minus three thousand, pop it. Then the queue size is the answer. |
| 10 | 94.2 | 6.8 | Complexity / recap | Each ping enters and leaves once: amortized big O of one time. Queue the window; expire from the front. |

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
