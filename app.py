from flask import Flask, render_template, request, jsonify
import cv2
import numpy as np
from scipy.signal import find_peaks
import base64

app = Flask(__name__)

signal = []
FPS = 30
DURATION = 10

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    global signal

    img = request.json["image"]
    img = base64.b64decode(img.split(",")[1])
    np_img = np.frombuffer(img, np.uint8)
    frame = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

    green = frame[:, :, 1]
    signal.append(np.mean(green))

    if len(signal) >= FPS * DURATION:
        s = np.array(signal)
        s -= np.mean(s)
        peaks, _ = find_peaks(s, distance=15)
        bpm = int((len(peaks) / DURATION) * 60)
        signal = []
        return jsonify({"bpm": bpm})

    return jsonify({"status": "collecting"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
