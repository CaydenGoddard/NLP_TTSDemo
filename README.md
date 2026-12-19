# NLP_TTSDemo

Assignment 16.5: Text-to-Speech Demo and Analysis

A Python program that turns a short passage into spoken audio with **pyttsx3**, saves each result as a `.wav` file, plays it back, and then has a human listener rate the output on a MOS-style (Mean Opinion Score) 1–5 scale.

## What it does

1. **Shows the text** being synthesized in the console.
2. **Default clip:** speaks the text with the chosen voice at 175 wpm and saves it to `output_audio.wav`.
3. **Rate comparison:** speaks the same text at 140, 175 and 230 wpm and saves each to `audio_output/`. Lists every installed voice (change `VOICE_INDEX` to try another).
4. Built on the course `TTS_Template.py` (initialize_engine, configure_voice, speak_text, save_to_file).
5. **Listener evaluation:** prompts for 1–5 ratings of pronunciation, pacing, clarity, naturalness and voice quality for each clip.
6. **Summary table:** prints all scores and an average (MOS) per clip, plus the highest-rated clip.

## Text synthesized

> Attention, students: the NLP lab in Room 204 will close early on Friday, December 18th, at 3:30 p.m. Please save your work, back up your GitHub repos, and log out. Questions? Email Dr. Smith before then.

The passage was picked to test hard cases: a number (204), an ordinal date (18th), a time (3:30 p.m.), abbreviations (NLP, Dr.), a brand name (GitHub), a question, and commas and colons that should cause pauses.

## How to run

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python TTS.py
```

On Linux, pyttsx3 also needs eSpeak: `sudo apt install espeak-ng`.


## Results and reflection


Evaluated as a human listener (informal MOS-style rating). Voice: Microsoft David Desktop (SAPI5), 175 wpm, volume 1.0.

| Criterion | Rating |
|---|---|
| Intelligibility | 5/5 (every word was clear) |
| Naturalness | Robotic (flat, even tone) |
| Pronunciation | Mostly correct; "GitHub" and "NLP" sounded awkward |
| Pauses | Natural at commas, the colon and periods |
| Speaking rate | 175 wpm felt about right |
| Estimated overall MOS | ~3/5 |

**1. What text did you choose to synthesize?**
A short lab-closing announcement (see "Text synthesized" above). I picked it because it contains a room number, an ordinal date, a time, abbreviations (NLP, Dr., p.m.), a brand name (GitHub), a question, and punctuation that should create pauses.

**2. What TTS tool or library did you use?**
pyttsx3, an offline Python library that uses the operating system's built-in voices (Microsoft SAPI5 on Windows). Output saved to `output_audio.wav`.

**3. Was the
