# 🎙️ Voice Recorder & Transcriber

A simple Python script to record audio from your microphone, save it as a `.wav` file, and optionally transcribe it into text using Google Speech Recognition.

## Features

- 🎤 Record audio directly from your mic (start/stop with ENTER key)
- 💾 Save recordings as `.wav` files with custom filenames
- ⚠️ Warns before overwriting existing files
- 📝 Optional transcription to `.txt` using Google Speech Recognition
- 📄 Transcribed text shown in a neatly boxed format in the terminal

## Requirements

```bash
pip install sounddevice numpy scipy SpeechRecognition
```

You also need a working microphone and an internet connection (required for Google's transcription API).

## Usage

```bash
python voice_recorder_styled.py
```

1. Press **ENTER** to start recording.
2. Press **ENTER** again to stop recording.
3. Enter a filename (or press ENTER to use the default `output.wav`).
4. Choose whether you want a text transcript (`y`/`n`).
5. If yes, enter a filename for the transcript (or use the default `transcript.txt`).

## Language Setting

Transcription language is controlled by the `LANGUAGE` variable at the top of the script:

```python
LANGUAGE = "en-IN"
```

- `"en-IN"` → Best if you speak mostly **English** (with a few Hindi words mixed in).
- `"hi-IN"` → Best if you speak mostly **Hindi** (with a few English words mixed in).


## Output Files

- Audio: saved as `.wav` (default: `output.wav`)
- Transcript: saved as `.txt` (default: `transcript.txt`)

## Notes

- If no audio is captured or the recording is unclear, an error message will be shown.
- If there's an internet/API issue during transcription, the script will notify you instead of crashing.

## 👨‍💻 Developer

**Ritesh Choudhary**  
*Building scalable AI systems for modern web applications.*

## ⭐ Support

If you find this project useful:

* ⭐ Star the repository
* 🍴 Fork and contribute
* 📢 Share with others

For support or queries: [📧 ritesh.rc.in@gmail.com](mailto:ritesh.rc.in@gmail.com)