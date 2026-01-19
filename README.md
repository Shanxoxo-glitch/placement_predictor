# 🎓 Placement Predictor

A machine learning-powered web application that predicts student placement chances based on IQ and CGPA scores. This project demonstrates the practical application of ML models in educational outcomes prediction.

## 🚀 Features

- **🤖 Machine Learning Integration**: Uses a pre-trained model (`model.pkl`) for accurate predictions
- **🎨 Modern UI/UX**: Beautiful, responsive web interface with gradient designs and smooth animations
- **⚡ Real-time Predictions**: Instant placement predictions with confidence scores
- **📊 Probability Analysis**: Detailed probability breakdown for placement outcomes
- **✅ Input Validation**: Smart validation for realistic IQ (50-200) and CGPA (0-10) ranges
- **📱 Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **🔒 Error Handling**: Comprehensive error handling for model loading and prediction failures

## 🛠️ Technology Stack

### Backend
- **Flask**: Lightweight Python web framework for API development
- **scikit-learn**: Machine learning library for model operations
- **NumPy**: Numerical computing for data preprocessing
- **Pickle**: Python serialization for model loading

### Frontend
- **HTML5**: Semantic markup structure
- **CSS3**: Modern styling with gradients and animations
- **JavaScript**: Dynamic form handling and AJAX requests
- **Bootstrap 5**: Responsive UI framework
- **Font Awesome**: Professional icon library

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git (for version control)

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/Shanxoxo-glitch/placement_predictor.git
cd placement_predictor
```

### 2. Create Virtual Environment
```bash
# For Windows
python -m venv venv
venv\Scripts\activate

# For macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Ensure Model File
Make sure you have the `model.pkl` file in the root directory. This is the trained machine learning model for placement prediction.

### 5. Run the Application
```bash
python app.py
```

The application will be available at `http://127.0.0.1:5000`

## 📖 Usage Guide

### Step 1: Access the Web Application
Open your browser and navigate to `http://127.0.0.1:5000`

### Step 2: Input Your Data
- **IQ Score**: Enter your IQ score (recommended range: 80-140, accepted: 50-200)
- **CGPA**: Enter your Cumulative Grade Point Average (recommended: 6.0-10.0, accepted: 0-10)

### Step 3: Get Prediction
Click the "Predict Placement" button to receive:
- **Placement Result**: "Placed" or "Not Placed"
- **Confidence Score**: Model's confidence in the prediction (if available)
- **Probability Breakdown**: Detailed probabilities for each outcome (if supported by model)

## 🏗️ Project Structure

```
placement_predictor/
├── app.py                 # Flask application with prediction API
├── model.pkl             # Trained machine learning model
├── requirements.txt      # Python dependencies
├── README.md            # Project documentation
└── templates/
    └── index.html       # Frontend web interface
```

## 🔧 API Endpoints

### GET `/`
- **Description**: Serves the main web interface
- **Response**: HTML page with prediction form

### POST `/predict`
- **Description**: Processes placement prediction
- **Request Body**:
  ```json
  {
    "iq": 120,
    "cgpa": 8.5
  }
  ```
- **Response**:
  ```json
  {
    "prediction": 1,
    "placement": "Placed",
    "confidence": 85.2,
    "probabilities": {
      "not_placed": 14.8,
      "placed": 85.2
    }
  }
  ```

## 📊 Model Information

The application uses a pre-trained machine learning model (`model.pkl`) that:
- Takes two input features: IQ score and CGPA
- Predicts binary placement outcome (0 = Not Placed, 1 = Placed)
- May provide probability scores for confidence assessment
- Was trained on historical placement data

## 🎨 UI/UX Features

- **Gradient Backgrounds**: Modern purple-blue gradient design
- **Animated Elements**: Smooth transitions and hover effects
- **Loading States**: Visual feedback during prediction processing
- **Result Cards**: Color-coded results (green for placed, red for not placed)
- **Progress Bars**: Visual representation of confidence scores
- **Form Validation**: Real-time input validation with helpful error messages

## 🐛 Troubleshooting

### Common Issues

1. **Model Not Found**
   - Ensure `model.pkl` is in the root directory
   - Check file permissions and path

2. **Dependencies Installation Error**
   - Update pip: `pip install --upgrade pip`
   - Try installing packages individually
   - Check Python version compatibility

3. **Port Already in Use**
   - Change port in `app.py`: `app.run(port=5001)`
   - Kill existing processes using the port

4. **Prediction Errors**
   - Verify input ranges (IQ: 50-200, CGPA: 0-10)
   - Check model compatibility with input format

### Debug Mode
Enable debug mode in `app.py` for detailed error logging:
```python
app.run(debug=True)
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 for Python code style
- Add comments for complex logic
- Test thoroughly before submitting
- Update documentation as needed

## 📝 Future Enhancements

- [ ] Add more input features (extracurricular activities, internships, etc.)
- [ ] Implement user accounts and prediction history
- [ ] Add data visualization for prediction trends
- [ ] Support for multiple ML models
- [ ] Export predictions to PDF/CSV
- [ ] Add multi-language support
- [ ] Implement model retraining interface

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **scikit-learn** for the machine learning framework
- **Flask** for the web framework
- **Bootstrap** for the UI components
- **Font Awesome** for the icons

## 📞 Contact

- **GitHub**: [@Shanxoxo-glitch](https://github.com/Shanxoxo-glitch)
- **Project Repository**: [placement_predictor](https://github.com/Shanxoxo-glitch/placement_predictor)

## ⭐ Star History

If this project helped you, please consider giving it a star! ⭐

---

**Note**: This is a demonstration project. Actual placement predictions should not be used as the sole basis for career decisions. Always consider multiple factors and seek professional guidance when making important career choices.
