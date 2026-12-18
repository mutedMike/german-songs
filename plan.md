# German Song Course (A1 → B1) with Suno — Plan

## Goal
Learn the vocabulary for A1–B1, plus the grammar for those levels, through catchy songs made with Suno.

- Starting level: about A2/B1, with gaps in vocabulary and grammar (picked up from living in Germany).
- Word source: **the official Goethe-Institut word lists** (Wortlisten), A1 ≈ 650 words, A2 ≈ +650, B1 ≈ +1,100.
- Songs are grouped by level.

## Background: has anyone done this?
- **Research on Suno:** a study used Suno songs to teach specialised legal and public-administration vocabulary. It found better retention and more motivation.
- **Research on repetition:** listening to songs helps vocabulary learning. Repeated listening and frequency of exposure increase the gains, so each word should come back more than once.
- **Existing projects:** small ones exist (a Udemy A1 song course, single Suno songs about articles). None covers the full Goethe lists systematically.

## Agreed
### What we learned from the first tests
- Vocabulary listed one word after another → little learning.
- Vocabulary with translation → better.
- Whole sentences → best, but on their own they don't teach the article. **So both are needed.**
- **English first, then German.** The rhyme lands on the German, so the German sticks.

### Verse format
1. **Word pair first, then a sentence.** For example, "the heating — die Heizung", then a German sentence that uses the word. The pair teaches the article; the sentence shows the word in use.
2. **One gender per verse:** a *der* verse, a *die* verse, a *das* verse. A gender with many words can get two verses.
3. **Verbs (and other words) go in their own section**, usually the bridge.
4. **Fixed order in every song: der → die → das → verbs → other words** (adjectives, adverbs …), then list verses. The position in the song becomes a memory hook: a word from the start of the song is *der*. A gender with many words can get two verses in a row; a missing gender is skipped. Intro, choruses and bridges can sit anywhere between them.
5. **No intro.** Every song starts straight with the first verse; Suno generates intros badly. An outro is fine.

### Words per song
- We tested 15 against 25 new words per song. **15 is better to listen to → standard is about 15 new words per song.**
- **Derived words travel with their main word** (die Abfahrt → abfahren) and don't count towards the 15.

### Chorus = grammar
- **Each song's grammar point goes in the chorus.** The chorus is the most repeated part of the song, and the grammar pattern stays the same while the vocabulary changes.
- **Real example sentences** that use the grammar, no lists or pronoun tables (no "der, den, dem…").
- **Short and catchy**, with few words.
- **Write the full chorus out on every repeat** in Suno, not just the `[Chorus]` tag.

### Variety: songs must differ (important)
When an LLM is given strict line-by-line rules, it produces nearly the same song every time with only the words swapped. That makes the songs blur together and hurts learning. So:
- **The rules above are principles, not a rigid template.** Fixed: English → German pairs with articles, sentences, one gender per verse, about 15 words, grammar in the chorus as real sentences.
- **Everything else should change from song to song:** verse length, line length and rhythm, rhyme pattern, song structure (intro/outro, where the choruses fall, extra or shorter sections; the der → die → das → verbs order stays fixed), the chorus shape, and the angle of the song (a story, a dialogue, a complaint, a love song, a list of plans…).
- **Don't give the LLM an earlier song as an example.** It will copy the structure. Give it the principles instead, and ask it to make the song clearly different from the previous ones.

### Suno style prompt
- **Every song file has a "Suno style" block** to paste into Suno's style field.
- **Two parts: a short changing part first** (genre, a few instruments, tempo, mood), **then the fixed clarity part**, the same in every song:

```
energetic male lead in a warm mid-range with clipped, rhythmic staccato phrasing, clear crisp German diction, vocals loud and upfront, female backing vocals, polished radio production, simple melodic verses, very repetitive singalong chorus
```

- **Male lead, female backing vocals.** A female lead was much harder to understand in tests, so female voices are backing only.
- **No per-line voice tags** (`[Male]`, `[Female]`): Suno ignores them. Word pairs stay on one line: `the brake — die Bremse,`
- **Simple and catchy beats nice genres.** The song should stick even for someone with no music taste. Stick to a small pool of singalong styles:
  - high energy: dance-pop, German electro-pop, party pop-rock anthem, 90s Eurodance, disco-pop
  - mid energy: modern acoustic pop, catchy mid-tempo pop, summer pop, acid jazz funk (Jamiroquai-like: wah-wah guitar, Rhodes, string stabs), mid-tempo pop-rock, gospel-pop, worship-pop anthem (made for singing along)
- **No Schlager, nothing folky:** no whistling, no campfire or country feel. Acoustic guitar is welcome as modern acoustic pop: rhythmic strumming, percussive guitar taps, loop-pedal feel, soft beat (Ed Sheeran-like; describe the sound, Suno blocks artist names).
- **Mix the energy:** not too many pumping songs in a row; whole batches can be mid energy.
- **Tempo about 90–128 BPM.**
- **Variety comes from rotating that pool, the mood and the song's story**, not from unusual genres. Don't use the same style twice in a row.
- **No rap sections, no artist names.**

### Which words may appear around the target words
- **Song order is learning order** (A1-01, A1-02 … B1-92).
- The words around the target words come from: the words already known, all lower levels, and earlier songs of the same level. Reusing earlier songs' words also brings them back for repetition.
- **Up to 1–2 "preview" words per song** may come from later songs. They'll sound familiar when they come up as targets later.
- A1 is looser, because the first songs have almost nothing to build on.
- `tools/allowed_words.py <song>` lists the allowed words for a song.

### Already known (no songs needed)
- **Grammar:** regular present-tense endings (-e, -st, -t …).
- **Verbs, present tense:** sein, haben, können, wollen, müssen, gehen, fahren, kaufen, brauchen, heißen. Their other tenses (Perfekt, Präteritum) still get practised.
- **Words:** und, aber, nein, ja, ich, du, er, sie, es, wir, der/die/das, ein/eine, bitte, danke, jetzt, heute, das Brot, das Brötchen, das Buch, die CD.
- **Word groups:** basic numbers, months, seasons, weekdays (the adverbs *montags…*, *wochentags* are still to learn).
- **Still to practise:** ihr and sie (plural) / Sie, and **the articles of almost all nouns**.

## Song plan
- **186 songs:** A1 47, A2 47, B1 92. About 14 main words per song, plus derived words and occasional list verses (colours, telling the time …).
- Songs within a level alternate between themes (22 themes based on the Goethe topic areas).
- Each level has its own grammar progression for the choruses (A1: 20 points, A2: 19, B1: 22); each point comes up about 2–4 times.
- Grammar words (prepositions, connectors, question words …) have their own songs, matched to fitting grammar.

## Where things live
- **Claude Sheet "German A1–B1 Song Curriculum"**: the live tracker (Known ticks, Song # per word, song status, progress).
- **This repo**: the plan, the lyrics (`songs/<level>/<song>.md`), and CSV snapshots of the sheet in `data/` (refreshed when the sheet changes).

## Open questions (not decided yet)
- Also use the song's grammar in the verse sentences, so it gets extra repetition.
