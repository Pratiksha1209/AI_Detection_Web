from flask import Flask, render_template, Response
from camera import generate_frames, color_frames

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/color')
def color():
    return render_template('color.html')

@app.route('/object')
def object_detection():
    return render_template('object.html')

@app.route('/qr')
def qr():
    return render_template('qr.html')

@app.route('/video')
def video():
    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )

@app.route('/color_video')
def color_video():
    return Response(
        color_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )

if __name__ == '__main__':
    app.run(debug=True)