HANDWRITTEN SIGNATURE RECOGNITION THROUGH DEEP LEARNING 
Video Demo: https://youtu.be/yYIkj6r1fR0
Descripion:
This project creates a web app using Flask to recognize signatures and check if they're real. It uses a TensorFlow/Keras model that's already trained to guess if a signature is genuine or fake. The app handles uploaded signature pictures, gets them ready for the model, and makes predictions based on how sure it is.

Tech-Stack:
	The tech stack for the handwritten signature recognition project described is:

Backend Framework: Flask

Machine Learning Library: TensorFlow/Keras

Image Preprocessing: OpenCV (for resizing, grayscaling, and preparing images)

Data Encoding: Scikit-learn’s LabelEncoder (to map signature classes to numbers)

Frontend: HTML (index.html) for user interaction and displaying results

Deployment: Local Flask server (debug=True) with options to deploy on AWS, Heroku, or Google Cloud


Key Features:
Signature Recognition: Spots what type of signature it is using a trained AI model.

Authenticity Check: Labels signatures as "fake" if the model isn't very confident.

Web Interface: Has a front-end webpage (index.html) for users to interact with.

REST API: Provides a way (/predict) to upload and analyze signature images.

Technologies Used:
Backend Framework: Flask

Machine Learning Library: TensorFlow/Keras

Preprocessing Tools: OpenCV to resize images and turn them gray

Data Encoding: Scikit-learn's LabelEncoder to map classes to numbers
Deployment: Works on your computer when debug=True, but you can also put it on AWS, Heroku, or Google Cloud.



How It Works:
Image Upload: People add a signature picture through the website or API.

Image Preprocessing: The system makes the picture 128x128 pixels, turns it black and white, adjusts its values, and changes its shape.

Model Prediction: The adjusted picture goes into the deep learning model to figure out what class it belongs to.
Confidence Thresholding: The system labels a signature as "fake" if the model's confidence falls under 70%. If not, it gives back the predicted class.

Result Display: Users see the prediction outcome on the web interface or get it as JSON through the API.

Example Usage:
To get started, run python test.py to launch the Flask server.

Go to http://127.0.0.1:5000/ in your web browser.

Add a signature image and check out the prediction.

API Endpoint:
POST /predict

Input: You need to send a signature image file.

Output: You'll receive a JSON response that says {'prediction': 'genuine'} or {'prediction': 'fake'}.
