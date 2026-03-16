from flask import Flask, request, jsonify
from deepface import DeepFace
import cv2
import os
import json

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
RESULT_FOLDER = "results"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

@app.route("/detect-emotion", methods=["POST"])
def detect_emotion():
    if "image" not in request.files:
        return jsonify({"error": "No image received"}), 400

    image = request.files["image"]
    image_path = os.path.join(UPLOAD_FOLDER, "captured.jpg")
    image.save(image_path)

    try:
        result = DeepFace.analyze(
            img_path=image_path,
            actions=["emotion"],
            enforce_detection=False
        )

        emotion = result[0]["dominant_emotion"]

        output = {
            "emotion": emotion,
            "all_emotions": result[0]["emotion"]
        }

        with open(os.path.join(RESULT_FOLDER, "emotion.json"), "w") as f:
            json.dump(output, f, indent=4)

        return jsonify(output)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
