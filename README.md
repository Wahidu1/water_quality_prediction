# 💧 Water Potability Prediction System

This project is a Machine Learning-driven application that predicts whether water is safe for drinking (potable) based on various water quality parameters. The system features a user-friendly web interface built with **Gradio**.

## 🚀 Key Features

- **ML Prediction**: Uses a trained pipeline (Random Forest/XGBoost/etc.) to classify water potability.
- **Interactive UI**: A sleek Gradio interface for real-time predictions.
- **Probability Scores**: Displays the model's confidence for each prediction.
- **Comprehensive Parameters**: Analyzes 9 key water quality factors.

## 📁 Project Structure

- `app.py`: The main entry point for the Gradio web application.
- `best_model.pkl`: The serialized trained machine learning model.
- `requirements.txt`: List of Python dependencies.
- `Final_Exam_(ML).ipynb`: Notebook containing the model training and evaluation process.
- `water_potability.csv`: The dataset used for training and testing.

## 🛠️ Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Wahidu1/water_quality_prediction.git
    cd water_quality_prediction
    ```

2.  **Create and activate a virtual environment**:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 💻 Usage

To launch the prediction system, run:

```bash
python app.py
```

The app will start a local server, and a public link will be generated (via `share=True`) for easy access.

## 📊 Dataset Parameters

The model considers the following features:
- **pH**: Acid-base balance.
- **Hardness**: Capacity of water to precipitate soap.
- **Solids**: Total dissolved solids (TDS).
- **Chloramines**: Concentration of chloramines.
- **Sulfate**: Amount of sulfate.
- **Conductivity**: Electrical conductivity.
- **Organic Carbon**: Amount of organic carbon.
- **Trihalomethanes**: Amount of THMs.
- **Turbidity**: Light-emitting property of water.

---
🧠 **Model:** Trained Machine Learning Pipeline
📊 **Dataset:** Water Potability
