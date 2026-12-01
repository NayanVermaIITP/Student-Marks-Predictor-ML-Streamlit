# Student-Marks-Predictor-ML-Streamlit

# Student Marks Prediction using Machine Learning

A beginner-friendly Machine Learning web application built using **Python, Scikit-learn, and Streamlit** that predicts a student's expected examination marks based on the number of study hours.

## Project Overview

This project uses Linear Regression, a supervised Machine Learning algorithm, to estimate student marks based on study hours.

Users can enter their daily study hours and get an instant marks prediction through an interactive Streamlit web interface.

## Features

- Predict student marks based on study hours.
- Linear Regression Machine Learning model.
- Interactive Streamlit user interface.
- Display training dataset.
- Model performance evaluation using R² score.
- Simple and beginner-friendly implementation.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data handling |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Streamlit | Web application interface |

## Project Structure

```text
student-marks-prediction/
│
├── app.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/student-marks-prediction.git
```

### 2. Navigate to the project directory

```bash
cd student-marks-prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser at:

`http://localhost:8501`

## Machine Learning Workflow

1. Create a sample student dataset.
2. Separate independent variable (Study Hours) and dependent variable (Marks).
3. Train the Linear Regression model.
4. Accept study hours from the user.
5. Predict examination marks.
6. Evaluate model performance using R² score.

## Sample Dataset

| Study Hours | Marks |
|---:|---:|
| 1 | 15 |
| 2 | 20 |
| 3 | 30 |
| 4 | 40 |
| 5 | 50 |
| 6 | 60 |
| 7 | 65 |
| 8 | 75 |
| 9 | 85 |
| 10 | 95 |

## Model

**Algorithm:** Linear Regression

The model learns the relationship between study hours and examination marks.

**Evaluation Metric:** R² Score

Note: This project uses a small, manually created sample dataset for educational purposes. Predictions are illustrative and should not be considered reliable real-world academic forecasts.

## Future Improvements

- Use a larger real-world student dataset.
- Add multiple input features such as attendance, previous marks, and sleep hours.
- Compare different Machine Learning algorithms.
- Improve model evaluation using train-test splitting.
- Add data visualization.

## Author

**Nayan Verma**

GitHub: [NayanVermaIITP](https://github.com/NayanVermaIITP)

---

If you find this project useful, feel free to star the repository!
