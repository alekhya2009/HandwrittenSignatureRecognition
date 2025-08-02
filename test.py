from flask import Flask, request, jsonify, render_template 
import tensorflow as tf 
from tensorflow.keras.models import load_model 
import numpy as np 
import cv2 
from sklearn.preprocessing import LabelEncoder 
 
app = Flask(__name__) 
model = load_model('model/signature_recognition_model.keras') 
label_encoder = LabelEncoder() 
label_encoder.classes_ = np.load('model/classes.npy', allow_pickle=True) 
 
def preprocess_image(image): 
    """ 
    Preprocess the image for prediction. 
    """ 
    image = cv2.imdecode(np.frombuffer(image.read(), np.uint8), 
cv2.IMREAD_GRAYSCALE) 
    image = cv2.resize(image, (128, 128)) 
    image = image.reshape(1, 128, 128, 1) / 255.0 
    return image 
 
@app.route('/') 
def index(): 
    return render_template('index.html') 
 
@app.route('/predict', methods=['POST']) 
def predict(): 
    file = request.files['file'] 
    image = preprocess_image(file) 
    prediction = model.predict(image) 
    max_confidence = np.max(prediction) 
    predicted_class = label_encoder.inverse_transform([np.argmax(prediction)])[0] 
     
    # If confidence is lower than a threshold, classify as fake 
    threshold = 0.7  # Adjust this threshold based on your requirement 
    if max_confidence < threshold: 
        return jsonify({'prediction':'fake'}) 
    else: 
        return jsonify({'prediction': predicted_class}) 
 
if __name__ == '__main__': 
    app.run(debug=True)