import os
import uuid
from gtts import gTTS  # Import gTTS instead of elevenlabs
# No API key or client setup is needed!

def text_to_speech_file(text: str, folder: str) -> str:
    
    # 1. Create the gTTS object.
    # 'lang='en'' is for English. 'slow=False' matches your 'speed=1.0'.
    tts = gTTS(text=text, lang='en', slow=False)

    # 2. Define the save path (identical to your original code)
    save_file_path = os.path.join(f"user_uploads/{folder}", "audio.mp3")

    # 3. (IMPROVEMENT) Ensure the directory exists before saving
    # Your original code would crash if the folder wasn't already made
    os.makedirs(os.path.dirname(save_file_path), exist_ok=True)

    # 4. Save the audio directly to the file
    # This one line replaces the entire 'with open...' streaming loop
    tts.save(save_file_path)

    # 5. Print success message (identical to your original code)
    print(f"{save_file_path}: A new audio file was saved successfully!")

    # 6. Return the path (identical to your original code)
    return save_file_path


# Example call (identical to your original code)
# text_to_speech_file("Hey I am a good boy and its the python course", "ac9a7034-2bf9-11f0-b9c0-ad551e1c593a")