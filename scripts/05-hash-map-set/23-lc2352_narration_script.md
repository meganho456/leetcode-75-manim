# 2352. Equal Row and Column Pairs — Narration Script & Segment Manifest

Video: `lc2352_equal_row_and_column_pairs_voiceover.mp4` (1920×1080@30).
Narration: **generic synthetic English voice (Kokoro af_heart)** — not Megan's
voice, not a clone of any real person, and not a stand-in for re-recording.
Script: 198 words in 10 segments, written to be spoken
(letters and symbols spelled as they should sound). Speed 1.0; segment starts
re-timed within each beat window for Kokoro's pace.

## Segments

| # | Start (s) | Duration (s) | Beat | Exact spoken text |
|---|-----------|--------------|------|-------------------|
| 01 | 1.07 | 7.6 | Title / hook | Equal Row and Column Pairs. Count every pair where a full row exactly equals a full column, read top to bottom. |
| 02 | 12.56 | 6.3 | Example grid, duplicate rows | Our grid has rows one one two, one one two again, and two two one. Those duplicate rows will matter. |
| 03 | 22.85 | 6.9 | Intuition: count then look up | Instead of comparing every row against every column, count the rows once, then look each column up in that counter. |
| 04 | 33.89 | 5.4 | Rows into counter | Hash each row as a tuple. One one two appears twice, and two two one appears once. |
| 05 | 43.53 | 6.3 | Column 0: +2 | Read column zero top to bottom: one one two. The counter says two rows match, so add two pairs. |
| 06 | 53.53 | 5.3 | Column 1: +2 | Column one is also one one two. Add two more pairs, and the running total reaches four. |
| 07 | 62.84 | 5.8 | Column 2: +1 = 5 | Column two reads two two one, matching exactly one row. Add one, for five pairs in total. |
| 08 | 72.37 | 7.4 | Edge: duplicates multiply | Notice the duplicates: a single column matched two separate identical rows, so it contributed two pairs, not one. |
| 09 | 83.36 | 6.8 | Code | In Python, count the row tuples with Counter, build each column as a tuple, and add its count from the row counter. |
| 10 | 93.93 | 8.2 | Complexity / recap | There are n rows and n columns, each of length n, so time and space are big O of n squared. Count rows, then look up columns. |

Narration audio for each segment is in `narration_segments_kokoro/`
as `01.mp3` … `10.mp3`, matching the numbers above. The voiced video was made by
delaying each segment to its start time, mixing, loudness-normalizing
(−16 LUFS target, true peak −1.5 dB), and copying the video stream unchanged.

## Regenerating narration later

Segments are kept numbered with exact text and start times above so narration
can be regenerated (e.g. with another commercially-licensed engine) and re-muxed
onto the same video — no re-render needed.

## Notes

- Keep this manifest with the video: it is the single source of truth for what is
  said, when, and which file replaces which segment.
- Pronunciation of the synthetic narration was not verified by ear; check before publishing.
- Disclosure for publishing: narration is a generic synthetic English voice
  (Kokoro af_heart).
