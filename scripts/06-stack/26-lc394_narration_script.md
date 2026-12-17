# 394. Decode String — Narration Script & Segment Manifest

Video: `lc394_decode_string_voiceover.mp4` (106.8s, 1920×1080@30)
Voice: a generic synthetic English voice (**Kokoro, af_heart**,
Apache-2.0). It is **not** Megan's voice and not a clone of it.
Script: 278 words in 10 segments, written to be spoken (numbers and
symbols spelled as they should sound). Mixed loudness-normalized to about
−16 LUFS with true peak at or below −1.1 dB. Pronunciation was not
verified by ear.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 0.35 | 6.83 | Title / hook | Decode String. A number with brackets means repeat what is inside, and those repeats can nest inside each other. |
| 02 | 7.43 | 9.58 | Example + rule | Three, bracket, A, two, bracket, C, close, close decodes to A C C, repeated three times. The inner part builds first, then the outer repeat copies it. |
| 03 | 17.26 | 8.19 | Intuition: stack of frames | Keep the text built so far, plus the count being read. An open bracket pauses the outer work by pushing both onto a stack of frames. |
| 04 | 25.70 | 8.62 | Count 3, push frame, letter a | Digit three sets the count. The open bracket pushes the empty text with three, and starts fresh. Then the letter A joins the current text. |
| 05 | 34.75 | 12.25 | Nested 2[c] expands to acc | Digit two is a new inner count. The next open bracket pushes A with two, on top of the stack. C starts the innermost text, and the close bracket pops A with two, giving A plus C repeated twice. |
| 06 | 49.55 | 10.50 | Outer repeat: accaccacc | The last close bracket pops the empty text with three, so A C C repeats three times. The stack is empty, and A C C A C C A C C is the decoded string. |
| 07 | 60.30 | 11.37 | Edge cases: multi-digit / plain letters | Edge cases: counts can have several digits, so twelve, bracket, A, close means twelve A's, built digit by digit. And plain letters outside brackets pass straight into the output. |
| 08 | 73.25 | 9.94 | Code: digit + push | In code there are four cases per character. Digits build the count, ten times plus the new digit. An open bracket saves the current text and count as a frame. |
| 09 | 83.45 | 9.98 | Code: expand + append | A close bracket restores the saved text and appends the current text repeated k times. Letters append directly, and at the end, the current text is the answer. |
| 10 | 93.68 | 7.13 | Complexity / recap | Time and space scale with the length of the decoded output. Open bracket pushes a frame; close bracket expands it. |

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
- Review-before-publish only: nothing has been uploaded or published.
