from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory
from werkzeug.utils import secure_filename
import os
import uuid

app = Flask(__name__)

app.secret_key = "portfolio_secret_key"

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_RESUME = {"pdf"}

ALLOWED_FILES = {
    "pdf", "doc", "docx", "png", "jpg", "jpeg"
}


@app.route('/')
def home():
    uploaded_files = os.listdir(UPLOAD_FOLDER)
    return render_template('index.html', uploaded_files=uploaded_files)


@app.route('/upload/<upload_type>', methods=['POST'])
def upload_file(upload_type):

    file = request.files.get('file')

    if upload_type not in ["resume", "other"]:
        flash("Invalid upload type!")
        return redirect(url_for('home'))

    if not file or file.filename == "":
        flash("Please select a file!")
        return redirect(url_for('home'))

    filename = secure_filename(file.filename)

    if "." not in filename:
        flash("Invalid file name!")
        return redirect(url_for('home'))

    extension = filename.rsplit(".", 1)[1].lower()

    allowed = ALLOWED_RESUME if upload_type == "resume" else ALLOWED_FILES

    if extension not in allowed:
        flash("This file type is not allowed!")
        return redirect(url_for('home'))

    unique_name = str(uuid.uuid4()) + "_" + filename

    file.save(
        os.path.join(app.config["UPLOAD_FOLDER"], unique_name)
    )

    flash("File uploaded successfully!")

    return redirect(url_for('home'))


@app.route('/download/<filename>')
def download_file(filename):
    safe_name = secure_filename(filename)

    return send_from_directory(
        UPLOAD_FOLDER,
        safe_name,
        as_attachment=True
    )


@app.route('/delete/<filename>', methods=['POST'])
def delete_file(filename):
    safe_name = secure_filename(filename)
    file_path = os.path.join(UPLOAD_FOLDER, safe_name)

    if os.path.isfile(file_path):
        os.remove(file_path)
        flash("File deleted successfully!")
    else:
        flash("File not found!")

    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)
    