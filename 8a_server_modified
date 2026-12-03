"""Flask web server for the Emotion Detection application."""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")


@app.route("/emotionDetector")
def emot_detector():
    """Analyze text emotion and return formatted results."""
    text_to_analyze = request.args.get("textToAnalyze")
    response = emotion_detector(text_to_analyze)

    if response is None:
        return "Invalid text! Please try again!"

    if text_to_analyze is None:
        return "Invalid text! Please try again!"

    dominant = response["dominant_emotion"]
    response.pop("dominant_emotion")
    return (
        f"For the given statement, the system response is {response}. "
        f"The dominant emotion is {dominant}."
    )


@app.route("/")
def render_index_page():
    """Render the main index page."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
