from flask import Flask, render_template, request, redirect, url_for
import uuid
from werkzeug.utils import secure_filename
import os
from PIL import Image

UPLOAD_FOLDER = 'user_uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
if not os.path.exists("static/reels"):
    os.makedirs("static/reels")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        
        rec_id = request.form.get("uuid")
        desc = request.form.get("text")
        
        if not rec_id or not desc or not request.files:
            myid = uuid.uuid1()
            return render_template("create.html", myid=myid, error="Missing text, images, or session ID.")

        folder_path = os.path.join(app.config['UPLOAD_FOLDER'], rec_id)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

        input_files = [] 

        for key, file in request.files.items():
            if file and file.filename:
                original_filename = secure_filename(file.filename)
                
                base_filename, _ = os.path.splitext(original_filename)
                new_filename = f"{base_filename}.jpg"
                save_path = os.path.join(folder_path, new_filename)

                try:
                    img = Image.open(file.stream)
                    img.convert("RGB").save(save_path, "JPEG")
                    input_files.append(new_filename)
                    print(f"Converted and saved: {new_filename}")
                    
                except Exception as e:
                    print(f"Error converting {original_filename}: {e}")
                    continue 

        with open(os.path.join(folder_path, "desc.txt"), "w") as f:
            f.write(desc)

        with open(os.path.join(folder_path, "input.txt"), "w") as f:
            for fl in input_files:
                f.write(f"file '{fl}'\nduration 1\n") 

        with open(os.path.join(folder_path, "_ready"), "w") as f:
            pass 

        return redirect(url_for('gallery'))

    myid = uuid.uuid1()
    return render_template("create.html", myid=myid)


@app.route("/gallery")
def gallery():
    reels = os.listdir("static/reels")
    reels.sort(reverse=True) 
    print(reels)
    return render_template("gallery.html", reels=reels)

if __name__ == "__main__":
    app.run(debug=True)