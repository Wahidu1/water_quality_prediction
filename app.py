import gradio as gr
import pandas as pd
import pickle
import numpy as np


# Load trained pipeline model

with open("best_model.pkl", "rb") as f:
    model = pickle.load(f)

# Feature order
FEATURE_COLUMNS = [
    "ph",
    "Hardness",
    "Solids",
    "Chloramines",
    "Sulfate",
    "Conductivity",
    "Organic_carbon",
    "Trihalomethanes",
    "Turbidity"
]

# Prediction function
def predict_potability(
    ph,
    Hardness,
    Solids,
    Chloramines,
    Sulfate,
    Conductivity,
    Organic_carbon,
    Trihalomethanes,
    Turbidity
):
    # Create input DataFrame in correct order
    input_df = pd.DataFrame(
        [[
            ph,
            Hardness,
            Solids,
            Chloramines,
            Sulfate,
            Conductivity,
            Organic_carbon,
            Trihalomethanes,
            Turbidity
        ]],
        columns=FEATURE_COLUMNS
    )

    # Predict
    prediction = model.predict(input_df)[0]

    # Optional: prediction probability (if classifier supports it)
    if hasattr(model, "predict_proba"):
        prob = model.predict_proba(input_df)[0][1]
        return (
            "✅ Potable Water" if prediction == 1 else "❌ Not Potable",
            f"{prob:.2%}"
        )

    return "✅ Potable Water" if prediction == 1 else "❌ Not Potable", "N/A"

# Gradio UI
with gr.Blocks(title="Water Potability Prediction") as app:

    gr.Markdown("""
    💧 Water Potability Prediction System
    Enter the **water quality parameters** below to predict whether the water is **safe for drinking**.
    """)

    with gr.Row():
        ph = gr.Number(label="pH", value=7.0)
        Hardness = gr.Number(label="Hardness", value=200)
        Solids = gr.Number(label="Solids", value=15000)

    with gr.Row():
        Chloramines = gr.Number(label="Chloramines", value=7.0)
        Sulfate = gr.Number(label="Sulfate", value=300)
        Conductivity = gr.Number(label="Conductivity", value=400)

    with gr.Row():
        Organic_carbon = gr.Number(label="Organic Carbon", value=10)
        Trihalomethanes = gr.Number(label="Trihalomethanes", value=80)
        Turbidity = gr.Number(label="Turbidity", value=3)

    predict_btn = gr.Button("🔍 Predict Potability", variant="primary")

    output_label = gr.Textbox(label="Prediction Result")
    output_prob = gr.Textbox(label="Potability Probability")

    predict_btn.click(
        fn=predict_potability,
        inputs=[
            ph,
            Hardness,
            Solids,
            Chloramines,
            Sulfate,
            Conductivity,
            Organic_carbon,
            Trihalomethanes,
            Turbidity
        ],
        outputs=[output_label, output_prob]
    )

    gr.Markdown("""
    ---
    🧠 **Model:** Trained Machine Learning Pipeline
    📊 **Dataset:** Water Potability
    """)

# Launch app

app.launch(share=True)
