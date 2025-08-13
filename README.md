# 🔥 Calories Burned Prediction System

A machine learning-powered web application that predicts calories burned during exercise using personal metrics and workout data.

![Frontend UI](assets/ui.png)

## 📋 Overview

This project uses machine learning algorithms to predict the number of calories burned during physical activity based on individual characteristics and exercise parameters. The system features a modern, responsive web interface built with Flask and includes comprehensive model training and comparison capabilities.

## ✨ Features

- **🤖 Machine Learning Prediction**: Multiple regression models including Random Forest, Decision Tree, Linear Regression, Gradient Boosting, and Neural Networks
- **🎨 Modern Web Interface**: Beautiful, responsive UI with gradient design and smooth animations
- **📊 Model Comparison**: Jupyter notebook for training and comparing different ML models
- **🔧 Easy Deployment**: Simple Flask application that can be run locally
- **📈 Performance Metrics**: Model evaluation using RMSE and other regression metrics

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd predict
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   cd src
   python app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:5000`

## 🎯 Usage

### Web Application

1. Open the web interface in your browser
2. Fill in the following information:
   - **Sex**: Male or Female
   - **Age**: Your age in years
   - **Height**: Your height in cm
   - **Weight**: Your weight in kg
   - **Duration**: Exercise duration in minutes
   - **Heart Rate**: Average heart rate during exercise (BPM)
   - **Body Temperature**: Body temperature in °C

3. Click **Predict Calories** to get your estimated calories burned

### Model Training

To retrain the models or experiment with different algorithms:

1. Open the Jupyter notebook:
   ```bash
   jupyter notebook notebooks/model_training.ipynb
   ```

2. Run all cells to train and compare different models
3. The best performing model will be saved to `models/best_model.pkl`

## 📁 Project Structure

```
predict/
├── README.md
├── requirements.txt
├── assets/
│   └── ui.png                    # Frontend screenshot
├── data/
│   ├── train.csv                 # Training dataset
│   └── test.csv                  # Test dataset
├── models/
│   ├── best_model.pkl           # Best performing trained model
│   └── old_best_model.pkl       # Previous model backup
├── notebooks/
│   ├── model_training.ipynb     # Model training and comparison
│   └── model_comparison.png     # Model performance visualization
├── outputs/
│   └── model_comparison.png     # Generated model comparison chart
└── src/
    ├── app.py                   # Flask web application
    └── templates/
        └── index.html           # Frontend HTML template
```

## 🧠 Machine Learning Models

The system evaluates and compares multiple regression algorithms:

- **Random Forest Regressor** ⭐ (Best performing)
- **Decision Tree Regressor**
- **Linear Regression**
- **Gradient Boosting Regressor**

Model selection is based on Root Mean Squared Error (RMSE) and other regression metrics.

## 📊 Dataset Features

The model uses the following input features:

| Feature | Description | Type |
|---------|-------------|------|
| Sex | Gender (0: Male, 1: Female) | Binary |
| Age | Age in years | Numeric |
| Height | Height in centimeters | Numeric |
| Weight | Weight in kilograms | Numeric |
| Duration | Exercise duration in minutes | Numeric |
| Heart Rate | Average heart rate (BPM) | Numeric |
| Body Temperature | Body temperature in °C | Numeric |

**Target Variable**: Calories burned during exercise

## 🛠️ Technology Stack

- **Backend**: Flask (Python web framework)
- **Machine Learning**: scikit-learn, pandas, numpy
- **Frontend**: HTML5, CSS3 (Embedded styling)
- **Data Analysis**: Jupyter Notebook, matplotlib
- **Model Persistence**: joblib

## 📈 Model Performance

The Random Forest Regressor was selected as the best performing model based on cross-validation results. Detailed performance metrics and comparisons can be found in the `model_training.ipynb` notebook.

**Made with ❤️ for fitness enthusiasts and data science learners**
