from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import os

app = Flask(__name__)

# Load the model
model_path = 'model.pkl'
if os.path.exists(model_path):
    try:
        with open(model_path, 'rb') as file:
            model = pickle.load(file)
        print("Model loaded successfully!")
    except Exception as e:
        print(f"Error loading model: {e}")
        model = None
else:
    print(f"Model file {model_path} not found!")
    model = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        if model is None:
            return jsonify({'error': 'Model not loaded'}), 500
        
        # Get data from request
        data = request.get_json()
        iq = float(data['iq'])
        cgpa = float(data['cgpa'])
        
        # Validate input ranges
        if not (50 <= iq <= 200):
            return jsonify({'error': 'IQ should be between 50 and 200'}), 400
        if not (0 <= cgpa <= 10):
            return jsonify({'error': 'CGPA should be between 0 and 10'}), 400
        
        # Make prediction
        features = np.array([[iq, cgpa]])
        prediction = model.predict(features)[0]
        prediction_proba = None
        
        # Try to get prediction probabilities if the model supports it
        if hasattr(model, 'predict_proba'):
            prediction_proba = model.predict_proba(features)[0].tolist()
        
        result = {
            'prediction': int(prediction),
            'placement': 'Placed' if prediction == 1 else 'Not Placed',
            'confidence': None
        }
        
        if prediction_proba:
            result['confidence'] = max(prediction_proba) * 100
            result['probabilities'] = {
                'not_placed': prediction_proba[0] * 100,
                'placed': prediction_proba[1] * 100 if len(prediction_proba) > 1 else 0
            }
        
        return jsonify(result)
        
    except ValueError as e:
        return jsonify({'error': 'Invalid input values'}), 400
    except Exception as e:
        return jsonify({'error': f'Prediction error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
