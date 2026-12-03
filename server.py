from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask('Emotion Detector')

@app.route('/emotionDetector')
def emot_detector():
    text_to_analyze = request.args.get('textToAnalyze')
    response = emotion_detector(text_to_analyze)

    if response == None:
        return 'Invalid text! Please try again!'

    elif text_to_analyze == None:
        return 'Invalid text! Please try again!'
    
    else:
        dominant = response['dominant_emotion']
        response.pop('dominant_emotion')
        return f'For the given statement, the system response is {response}. The dominant emotion is {dominant}.'

@app.route('/')
def render_index_page():
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)