# 338. Counting Bits — Narration Script & Segment Manifest

Video: `lc338_counting_bits_voiceover.mp4` (101.6s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**). It is
**not** Megan's voice and not a clone of it.
Script: 221 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.4 | 6.1 | Title / hook | Counting Bits. For every number from zero to n, count how many one bits it has, all in one pass. |
| 02 | 8.0 | 7.2 | Example n=6 counts | For n equals six, the answers are zero, one, one, two, one, two, two. Each entry counts the ones in binary. |
| 03 | 17.5 | 6.4 | Shift right drops last bit (13->6) | Shifting a number right by one drops its last bit. What remains is a smaller number we have already counted. |
| 04 | 25.4 | 6.5 | ans[i]=ans[i>>1]+(i&1), ans[13]=3 | So the answer for i is the answer for i shifted right by one, plus the dropped bit, which is i and one. |
| 05 | 34.3 | 8.2 | Table i=0..4 | Start with zero. One is zero plus one. Two shifts to one, plus zero, giving one. Three shifts to one, plus one, giving two. |
| 06 | 42.9 | 8.6 | Table i=5..10 reusing answers | Continuing the table: four gives one, five and six give two, seven gives three, and by ten we reach two, reusing every earlier answer. |
| 07 | 56.4 | 6.8 | Edge cases: n=0, powers of two, odd/even | When n is zero, the answer is just a single zero. Powers of two always give one, since a single bit is set. |
| 08 | 67.5 | 5.6 | Code: ans=[0]*(n+1) | In code, make a list of zeros with n plus one slots, so index zero is already correct. |
| 09 | 74.1 | 7.3 | Code: reuse ans[i>>1] plus last bit | For each i from one to n, set answer of i to answer of i shifted right, plus i and one. Then return the list. |
| 10 | 85.8 | 7.8 | Complexity / recap | That is linear time. The output list takes linear space, with only constant extra space beyond it. Drop a bit, reuse its count. |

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
