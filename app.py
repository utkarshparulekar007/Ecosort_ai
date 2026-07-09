from flask import Flask, render_template, request, send_from_directory, url_for
from detect import detect_waste
from gemini import get_recommendation
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)


@app.route("/upload", methods=["POST"])
def upload():

    if "image" not in request.files:
        return "No file selected"

    file = request.files["image"]

    if file.filename == "":
        return "No file selected"

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)

    file.save(filepath)

    detections = detect_waste(filepath)

    if len(detections) == 0:
        return "No object detected"

    object_name = detections[0]["object"]
    confidence = detections[0]["confidence"]

    # Get AI recommendation from Gemini
    data = get_recommendation(object_name)

    return render_template(
        "result.html",
        image_path=url_for("uploaded_file", filename=file.filename),
        object_name=object_name.title(),
        confidence=confidence,
        category=data["category"],
        disposal=data["disposal"],
        impact=data["impact"],
        tip=data["tip"]
    )


if __name__ == "__main__":
    app.run(debug=True)