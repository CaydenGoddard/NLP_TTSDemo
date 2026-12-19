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

## Console output

<!-- Add your screenshots here, e.g.: -->
<!-- ![Synthesis output](screenshots/synthesis.png) -->
<!-- ![Ratings summary](screenshots/summary.png) -->

## Results and reflection

<!-- Paste your reflection answers here -->
