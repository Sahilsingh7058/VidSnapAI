# This file looks for new folders inside user uploads and converts them to reel if they are not already converted
import os 
from text_to_audio import text_to_speech_file
import time
import subprocess

def text_to_audio(folder):
    print("TTA - ", folder)
    with open(f"user_uploads/{folder}/desc.txt") as f:
        text = f.read()
    print(text, folder)
    text_to_speech_file(text, folder)

def create_reel(folder):
    command = f'''ffmpeg -f concat -safe 0 -i user_uploads/{folder}/input.txt -i user_uploads/{folder}/audio.mp3 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black" -c:v libx264 -c:a aac -shortest -r 30 -pix_fmt yuv420p static/reels/{folder}.mp4'''
    subprocess.run(command, shell=True, check=True)
    
    print("CR - ", folder)

if __name__ == "__main__":
    while True:
        print("Processing queue...")
        
        if not os.path.exists("done.txt"):
            with open("done.txt", "w") as f: pass

        with open("done.txt", "r") as f:
            done_folders = set(f.read().splitlines())

        folders = os.listdir("user_uploads") 
        for folder in folders:
            
            is_done = folder in done_folders
            is_ready = os.path.exists(os.path.join("user_uploads", folder, "_ready"))

            if not is_done and is_ready: 
                
                try:
                    print(f"--- Processing new folder: {folder} ---")
                    text_to_audio(folder) 
                    create_reel(folder)
                    
                    with open("done.txt", "a") as f:
                        f.write(folder + "\n")
                    print(f"--- Successfully processed {folder} ---")

                except Exception as e:
                    print(f"!!!!!!!! FAILED TO PROCESS {folder} !!!!!!!!")
                    print(f"ERROR: {e}")
        
        time.sleep(4)