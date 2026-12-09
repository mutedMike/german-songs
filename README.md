# German Songs

A self-made course for learning German vocabulary (Goethe A1–B1) and grammar through earworm songs made with Suno.

- `plan.md`: the course rules: verse format, chorus grammar, variety, which words may appear.
- `songs/<level>/<song>.md`: lyrics, one file per song, plus the words it covers. Paste the code block into Suno.
- `data/vocabulary.csv`: every word with level, article, English, theme, known flag and song.
- `data/songs.csv`: the song plan (theme, chorus grammar, words, status).
- `tools/allowed_words.py`: lists the words a song may use around its target words.

The live tracker is the Claude Sheet "German A1–B1 Song Curriculum"; the CSVs in `data/` are snapshots of it.

## Workflow for a new song
1. `python3 tools/allowed_words.py A1-01` to get the targets and the allowed words.
2. Write the lyrics following `plan.md`, without copying an earlier song's structure.
3. Save as `songs/A1/A1-01.md`, generate it in Suno, then mark it "Lyrics done" in the sheet.
