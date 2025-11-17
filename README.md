VidSnap AI 🎞️ — AI-Powered Auto Video Generator

VidSnap AI is a smart, automated video-generation platform.
Upload multiple images + a text description → get an auto-generated 9:16 portrait video reel with AI voiceover, perfectly formatted and ready to share.
🎯 Perfect for reels, stories, promos, announcements, and quick content creation.

✨ Features

📸 Multi-Image Upload
Upload multiple JPG, PNG, WebP images in one go.

🗣️ AI Voiceover (Text-to-Speech)
Convert your text description into an MP3 audio using Google TTS (gTTS).

🖼️ Image Standardization via Pillow
All images are auto-converted to .jpg to prevent FFmpeg format issues.

🎬 FFmpeg-Based Video Generation
Automatically creates a 1080×1920 (9:16) MP4 video synced with the audio length.

⚙️ Background Worker System
Uses a Producer/Consumer architecture for stable long-running tasks.

🗂️ Auto-Generated Video Gallery
Browse all your created reels instantly.

🚀 Architecture Overview

VidSnap AI uses a Producer/Consumer workflow to keep the Flask server fast and responsive.
1. Flask App (Producer)

The main web server (main.py) handles:
User opens /create → receives unique uuid.
Uploads images + text description.
App creates a unique folder under user_uploads/{uuid}/.

🔧 Pillow Pre-Processing:

Opens each uploaded image.
Converts to RGB.
Saves as .jpg (ensuring FFmpeg compatibility).
Saves text description as desc.txt.
Generates input.txt (FFmpeg image manifest).
Creates empty _ready file → marks folder as ready for processing.
Redirects user to /gallery.

2. Background Worker (Consumer)

The worker.py script continuously monitors for new jobs.
When it finds a ready folder:

🔊 Audio Generation:
Reads desc.txt → generates audio.mp3 using gTTS.

🎞️ Video Generation (FFmpeg):
Combines image sequence (input.txt) + audio (audio.mp3).
Ensures:

1080×1920 portrait output
Image scaling & padding
Video duration = audio duration

📁 Saves final MP4 file to:
static/reels/{uuid}.mp4

Marks job as complete by appending uuid to done.txt.

🧰 Tech Stack
Component	Technology
Backend	Python, Flask
Image Processing	Pillow (PIL)
Audio Generation	gTTS (Google Text-to-Speech)
Video Rendering	FFmpeg
Frontend	HTML, Jinja2, Bootstrap
Process Management	Subprocess, Producer/Consumer pattern

🖼️ Folder Structure
📂 vidsnap-ai
 ├── main.py
 ├── worker.py
 ├── requirements.txt
 ├── /templates
 ├── /static
 │    └── /reels
 ├── /user_uploads
 │    └── {uuid}/
 └── README.md

💡 Future Enhancements (Ideas)

Add background music support
Add AI-based image transitions
Add automatic subtitle generation
Add queue monitoring dashboard
Cloud deployment (Render / AWS / GCP)

❤️ Contributing

Pull requests are welcome!
For major changes, please open an issue to discuss what you'd like to improve.

⚡ Getting Started
🔧 Prerequisites

Python 3.x

FFmpeg installed globally on your system
(Run ffmpeg -version to verify)

📦 Installation
1. Clone the Repository
git clone https://github.com/your-username/vidsnap-ai.git
cd vidsnap-ai

2. Create a Virtual Environment
Windows:
python -m venv venv
.\venv\Scripts\activate

macOS / Linux:
python3 -m venv venv
source venv/bin/activate

3. Install Dependencies
Create requirements.txt with:
Flask
Pillow
gTTS

Then run:
pip install -r requirements.txt

▶️ Running the App

VidSnap AI requires two terminals running simultaneously.

Terminal 1 — Start the Flask Server
python main.py
This launches the site at:

http://127.0.0.1:5000

Terminal 2 — Start the Background Worker
python worker.py

You should see:
Processing queue...

Now open the site → upload images + description → generate video → view in the gallery.


