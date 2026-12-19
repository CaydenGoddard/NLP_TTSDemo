"""
TTS.py

Student Starter Template (completed)
Text-to-Speech (TTS) Demo - Assignment 16.5, NLP_TTSDemo

Instructions:
- Complete all TODO sections
- Convert text into speech
- Play the audio
- Save the output to a file

Extras beyond the template:
- Lists every installed voice
- Compares the same text at three speaking rates (saved as separate files)
- Lets you rate each clip 1-5 as a human listener (MOS-style) and prints a summary table
"""

import os

import pyttsx3


# -----------------------------
# SETTINGS
# -----------------------------
# Chosen to stress-test the engine: a number, an ordinal date, a time,
# abbreviations, a brand name, a question, and punctuation that should pause.
TEXT = (
    "Attention, students: the NLP lab in Room 204 will close early on "
    "Friday, December 18th, at 3:30 p.m. "
    "Please save your work, back up your GitHub repos, and log out. "
    "Questions? Email Dr. Smith before then."
)
OUTPUT_FILE = "output_audio.wav"

VOICE_INDEX = 0      # which installed voice to use (see the list printed at startup)
RATE = 175           # words per minute (pyttsx3 default is about 200)
VOLUME = 1.0         # 0.0 to 1.0

# Extra: speaking rates to compare
COMPARE_RATES = {"slow": 140, "normal": 175, "fast": 230}
COMPARE_DIR = "audio_output"
CRITERIA = ["pronunciation", "pacing", "clarity", "naturalness", "voice quality"]


# -----------------------------
# INITIALIZE ENGINE
# -----------------------------
def initialize_engine():
    """
    Initialize the TTS engine.
    """

    # Initialize the pyttsx3 engine (uses SAPI5 on Windows, NSSpeech on macOS, eSpeak on Linux)
    engine = pyttsx3.init()

    return engine


# -----------------------------
# CONFIGURE VOICE
# -----------------------------
def configure_voice(engine, rate=RATE, volume=VOLUME, voice_index=VOICE_INDEX):
    """
    Configure voice properties.
    """

    # Get available voices
    voices = engine.getProperty("voices")

    # Set a voice (fall back to the default if the index doesn't exist)
    if voices and 0 <= voice_index < len(voices):
        engine.setProperty("voice", voices[voice_index].id)

    # Set speaking rate
    engine.setProperty("rate", rate)

    # Set volume (0.0 to 1.0)
    engine.setProperty("volume", volume)

    return voices


# -----------------------------
# SPEAK TEXT
# -----------------------------
def speak_text(engine, text):
    """
    Play the speech audio.
    """

    # Use engine to speak the text
    engine.say(text)

    # Run the speech engine
    engine.runAndWait()


# -----------------------------
# SAVE AUDIO TO FILE
# -----------------------------
def save_to_file(engine, text, filename):
    """
    Save speech to an audio file.
    """

    # Save text to file
    engine.save_to_file(text, filename)

    # Run the engine to complete saving
    engine.runAndWait()


# -----------------------------
# EXTRA: RATE COMPARISON
# -----------------------------
def compare_rates(text):
    """
    Synthesize the same text at several speaking rates, saving and playing each.
    A fresh engine is used for each clip because pyttsx3 can stall when
    runAndWait() is called many times on one engine.
    """
    os.makedirs(COMPARE_DIR, exist_ok=True)
    clips = []
    for label, rate in COMPARE_RATES.items():
        filename = os.path.join(COMPARE_DIR, f"tts_{label}_{rate}wpm.wav")
        print(f"  {label:<6} ({rate} wpm): playing, then saving to {filename}")

        # One engine to speak...
        engine = initialize_engine()
        configure_voice(engine, rate=rate)
        speak_text(engine, text)
        engine.stop()

        # ...and a fresh one to save (avoids the Windows runAndWait hang)
        engine = initialize_engine()
        configure_voice(engine, rate=rate)
        save_to_file(engine, text, filename)
        engine.stop()
        clips.append(f"{label} ({rate} wpm)")
    return clips


# -----------------------------
# EXTRA: LISTENER RATINGS (MOS-style)
# -----------------------------
def ask_rating(prompt):
    """Ask for a 1-5 score; press Enter to skip."""
    while True:
        answer = input(f"    {prompt} (1-5, Enter to skip): ").strip()
        if answer == "":
            return None
        if answer.isdigit() and 1 <= int(answer) <= 5:
            return int(answer)
        print("    Please enter a number from 1 to 5.")


def rate_clips(clips):
    """Collect 1-5 ratings per criterion for each clip and print a summary table."""
    print("\nRate each clip: 1=Bad 2=Poor 3=Fair 4=Good 5=Excellent")
    results = []
    for clip in clips:
        print(f"\n  {clip}")
        scores = [ask_rating(c.capitalize()) for c in CRITERIA]
        rated = [s for s in scores if s is not None]
        mos = round(sum(rated) / len(rated), 2) if rated else None
        results.append((clip, scores, mos))

    print("\nSummary")
    header = f"{'Clip':<18}" + "".join(f"{c[:6]:>8}" for c in CRITERIA) + f"{'MOS':>7}"
    print(header)
    print("-" * len(header))
    for clip, scores, mos in results:
        row = f"{clip:<18}" + "".join(f"{(s if s is not None else '-'):>8}" for s in scores)
        print(row + f"{(mos if mos is not None else '-'):>7}")

    rated = [r for r in results if r[2] is not None]
    if rated:
        best = max(rated, key=lambda r: r[2])
        print(f"\nHighest rated: {best[0]} (MOS {best[2]})")


# -----------------------------
# MAIN
# -----------------------------
def main():
    print("Initializing TTS engine...")

    try:
        # Call initialize_engine()
        engine = initialize_engine()
    except Exception as e:
        print("ERROR initializing engine:", e)
        return

    # Configure voice settings
    voices = configure_voice(engine)

    print("\nAvailable voices:")
    for i, voice in enumerate(voices):
        marker = "  <- using" if i == VOICE_INDEX else ""
        print(f"  [{i}] {voice.name}{marker}")
    print(f"Rate: {RATE} wpm   Volume: {VOLUME}")

    print("\nText to synthesize:")
    print(TEXT)

    print("\nPlaying speech...")
    # Call speak_text()
    speak_text(engine, TEXT)

    engine.stop()

    print(f"\nSaving audio to {OUTPUT_FILE}...")
    # pyttsx3 on Windows can hang if runAndWait() is called again on the same
    # engine, so start a fresh engine (same settings) for saving.
    engine = initialize_engine()
    configure_voice(engine)
    # Call save_to_file()
    save_to_file(engine, TEXT, OUTPUT_FILE)
    engine.stop()

    print("\nDone! Your audio file should be saved.")
    if os.path.exists(OUTPUT_FILE):
        print(f"  {os.path.abspath(OUTPUT_FILE)} ({os.path.getsize(OUTPUT_FILE) / 1024:.1f} KB)")

    # Extras
    print("\nSpeaking-rate comparison:")
    clips = compare_rates(TEXT)
    rate_clips(clips)


if __name__ == "__main__":
    main()
