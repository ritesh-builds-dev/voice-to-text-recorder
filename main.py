import os
import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
import speech_recognition as sr

LANGUAGE = "en-IN"

def print_welcome():
    print("=" * 45)
    print("        🎙️  WELCOME TO VOICE RECORDER  🎙️")
    print("=" * 45)

def get_unique_filename(default_name, extension):
    while True:
        filename = input(f"\n📁 Enter file name (default: {default_name}): ").strip()
        if not filename:
            filename = default_name
        elif not filename.endswith(extension):
            filename += extension

        # Check agar file pehle se exist karti hai
        if os.path.exists(filename):
            choice = input(f"⚠️  Warning: '{filename}' already exists! Replace it? (y/n): ").strip().lower()
            if choice in ['y', 'yes']:
                return filename
            else:
                print("Enter a different file name.")
        else:
            return filename

def record_audio(samplerate=16000, channels=1):
    input("\n🎤 Press ENTER to START recording...")
    
    audio_chunks = []
    
    def callback(indata, frames, time, status):
        if status:
            print(f"⚠️  Warning: {status}")
        audio_chunks.append(indata.copy())

    print("🔴 Recording started... Press ENTER to STOP recording.")
    try:
        with sd.InputStream(samplerate=samplerate, channels=channels, dtype="int16", callback=callback):
            input()
    except KeyboardInterrupt:
        print("\n❌ Recording cancelled.")
        return None

    if not audio_chunks:
        print("❌ Error: Koi audio capture nahi hua.")
        return None

    print("✅ Recording stopped.")
    return np.concatenate(audio_chunks, axis=0)

def save_audio(audio_data, samplerate):
    audio_name = get_unique_filename("output.wav", ".wav")
    write(audio_name, samplerate, audio_data)
    print(f"💾 Audio saved as: {audio_name}")
    return audio_name

def transcribe_audio(audio_file):
    print("\n📝 Transcribing audio...")
    recognizer = sr.Recognizer()
    
    try:
        with sr.AudioFile(audio_file) as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.record(source)
            text = recognizer.recognize_google(audio, language=LANGUAGE)
            print("\n" + "-" * 100)
            print(f"📄 Transcribed Text\n{text}")
            print("-" * 100)
            txt_name = get_unique_filename("transcript.txt", ".txt")
            with open(txt_name, "w", encoding="utf-8") as f:
                f.write(text)
                
            print(f"💾 Text file saved as: {txt_name}")
            
    except sr.UnknownValueError:
        print("❌ Error: Audio clear nahi tha ya aawaz samajh nahi aayi.")
    except sr.RequestError as e:
        print(f"❌ Error: Internet connection ya API issue ({e}).")

def main():
    print_welcome()
    samplerate = 16000
    
    audio_data = record_audio(samplerate=samplerate)
    if audio_data is None:
        return
        
    audio_file = save_audio(audio_data, samplerate)
    
    need_text = input("\n🔎 Do you want to generate a text version? (y/n): ").strip().lower()
    if need_text in ['y', 'yes']:
        transcribe_audio(audio_file)

    print("\n👋 Done! Thanks for using Voice Recorder.")

if __name__ == "__main__":
    main()