from flask import Flask, request, jsonify, render_template, send_from_directory
from keras.models import load_model
from keras.preprocessing import image
import numpy as np
import base64
import tensorflow as tf

app = Flask(__name__, template_folder='templates', static_folder='static')

# Load the trained model
model = load_model('image_classifier_model.h5')

# Define image size
IMAGE_SIZE = (224, 224)

# Function to preprocess image data (same as before)
def preprocess_image(image_data):
    img = image.load_img(image_data, target_size=IMAGE_SIZE)
    img_array = image.img_to_array(img)
    img_array = tf.keras.applications.mobilenet_v2.preprocess_input(img_array)
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

# Function to classify an image (same as before)
def classify_image(image_data):
    img_array = preprocess_image(image_data)
    predictions = model.predict(img_array)
    score = tf.nn.softmax(predictions[0])
    class_index = np.argmax(score)
    class_names = ['wheat', 'sugar cane', 'jute', 'corn', 'rice']
    class_name = class_names[class_index]
    confidence = 100 * np.max(score)
    return class_name, confidence

@app.route('/classify', methods=['POST'])
def classify():
    if 'imageData' in request.form:
        image_data = request.form['imageData']
        image_data = base64.b64decode(image_data.split(',')[1])

        with open('temp_image.jpg', 'wb') as f:
            f.write(image_data)

        class_name, confidence = classify_image('temp_image.jpg')

        return jsonify({'class': class_name, 'confidence': f"{confidence:.2f}%"})
    else:
        return jsonify({'error': 'Image data not provided'}), 400

@app.route('/assets/<filename>')
def serve_images(filename):
    print (f"serving: {filename}")
    return send_from_directory('assets', filename)  


@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True) 
