
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="CKD Explainable AI Dashboard",
    page_icon="🩺",
    layout="wide"
)

ROOT = Path(__file__).resolve().parents[1]

RESULTS_DIR = ROOT / "outputs" / "CKD_Final_Results"
SHAP_DIR = ROOT / "outputs" / "CKD_SHAP_Stage15_Backup_COMPLETE"

# --------------------------------------------------
# LOAD PROJECT RESULTS
# --------------------------------------------------

@st.cache_data
def load_results():
    performance = pd.read_csv(
        RESULTS_DIR / "Final_Test_Performance.csv"
    )

    confusion = pd.read_csv(
        RESULTS_DIR / "Final_Confusion_Matrices.csv"
    )

    return performance, confusion


try:
    performance, confusion = load_results()
except Exception as error:
    st.error("Could not load project result files.")
    st.write("Please check the extracted folders inside outputs.")
    st.code(str(error))
    st.stop()

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🩺 Explainable AI for Chronic Kidney Disease")
st.markdown(
    "### Machine Learning Classification and SHAP-Based Explainability"
)

st.caption(
    "NHANES 2021–2023 | Adult population | Research project"
)

st.divider()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("Dashboard Navigation")

section = st.sidebar.radio(
    "Select a section",
    [
        "Project Overview",
        "Model Performance",
        "Confusion Matrices",
        "SHAP Explainability",
        "Methodology & Limitations"
    ]
)

# --------------------------------------------------
# PROJECT OVERVIEW
# --------------------------------------------------

if section == "Project Overview":

    st.header("Project Overview")

    st.write(
        "This project investigates machine learning approaches "
        "for classifying CKD-associated kidney marker patterns "
        "among adults using NHANES 2021–2023 data."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Eligible adults", "5,552")
    c2.metric("Positive patterns", "949")
    c3.metric("Negative patterns", "4,603")
    c4.metric("Weighted prevalence", "13.91%")

    st.divider()

    st.subheader("Research Question")

    st.info(
        "How effectively can machine learning models classify "
        "CKD-associated kidney marker patterns among adults, "
        "and how can SHAP explain the features influencing predictions?"
    )

    st.subheader("Project Workflow")

    st.write(
        """
        1. NHANES data collection and integration
        2. Data cleaning and preprocessing
        3. eGFR and albumin-to-creatinine ratio calculation
        4. CKD-associated pattern classification
        5. Machine learning model development
        6. Final test-set evaluation
        7. SHAP-based model explainability
        """
    )

    st.subheader("Dataset Summary")

    st.write(
        """
        - Data source: CDC NHANES 2021–2023
        - Population: Adults aged 18–80
        - Eligible records with complete kidney measures: 5,552
        - Positive target patterns: 949
        - Negative target patterns: 4,603
        """
    )

# --------------------------------------------------
# MODEL PERFORMANCE
# --------------------------------------------------

elif section == "Model Performance":

    st.header("Model Performance Comparison")

    st.write(
        "Compare the final test-set performance of the three models."
    )

    metric = st.selectbox(
        "Choose evaluation metric",
        [
            "PR-AUC",
            "ROC-AUC",
            "Accuracy",
            "Precision",
            "Recall",
            "F1-Score"
        ]
    )

    chart = px.bar(
        performance,
        x="Model",
        y=metric,
        color="Model",
        text_auto=".3f",
        title=f"Model Comparison — {metric}"
    )

    chart.update_layout(
        yaxis_range=[0, 1],
        showlegend=False
    )

    st.plotly_chart(chart, use_container_width=True)

    st.subheader("Complete Performance Table")

    st.dataframe(
        performance.round(4),
        use_container_width=True,
        hide_index=True
    )

    best_model = performance.loc[
        performance["PR-AUC"].idxmax()
    ]

    st.success(
        f"Highest PR-AUC: {best_model['Model']} "
        f"({best_model['PR-AUC']:.4f})"
    )

    st.warning(
        "The models show limited positive-class recall at the "
        "default 0.5 threshold. These results do not establish "
        "clinical screening suitability."
    )

# --------------------------------------------------
# CONFUSION MATRICES
# --------------------------------------------------

elif section == "Confusion Matrices":

    st.header("Confusion Matrix Analysis")

    selected_model = st.selectbox(
        "Select model",
        confusion["Model"].tolist()
    )

    row = confusion[
        confusion["Model"] == selected_model
    ].iloc[0]

    matrix = [
        [int(row["TN"]), int(row["FP"])],
        [int(row["FN"]), int(row["TP"])]
    ]

    fig = go.Figure(
        data=go.Heatmap(
            z=matrix,
            x=["Predicted Negative", "Predicted Positive"],
            y=["Actual Negative", "Actual Positive"],
            text=matrix,
            texttemplate="%{text}",
            colorscale="Blues",
            showscale=True
        )
    )

    fig.update_layout(
        title=f"{selected_model} — Confusion Matrix",
        xaxis_title="Predicted Class",
        yaxis_title="Actual Class"
    )

    st.plotly_chart(fig, use_container_width=True)

    a, b, c, d = st.columns(4)

    a.metric("True Negatives", int(row["TN"]))
    b.metric("False Positives", int(row["FP"]))
    c.metric("False Negatives", int(row["FN"]))
    d.metric("True Positives", int(row["TP"]))

    st.subheader("Sensitivity and Specificity")

    x, y = st.columns(2)

    x.metric("Sensitivity", f"{row['Sensitivity']:.2%}")
    y.metric("Specificity", f"{row['Specificity']:.2%}")

# --------------------------------------------------
# SHAP EXPLAINABILITY
# --------------------------------------------------

elif section == "SHAP Explainability":

    st.header("Explainable AI — SHAP Analysis")

    st.write(
        "SHAP (SHapley Additive exPlanations) helps interpret "
        "how individual features contribute to model predictions."
    )

    model_files = {
        "Logistic Regression": "LR_SHAP_Summary.png",
        "Random Forest": "RF_SHAP_Summary.png",
        "Gradient Boosting": "GB_SHAP_Summary.png"
    }

    selected_model = st.selectbox(
        "Choose model for SHAP analysis",
        list(model_files.keys())
    )

    image_path = SHAP_DIR / model_files[selected_model]

    if image_path.exists():
        st.image(
            str(image_path),
            caption=f"{selected_model} — SHAP Summary Plot",
            use_container_width=True
        )
    else:
        st.warning(f"SHAP image not found: {image_path.name}")

    st.divider()

    st.subheader("Feature Importance")

    importance_files = {
        "Logistic Regression": "LR_SHAP_Feature_Importance.csv",
        "Random Forest": "RF_SHAP_Feature_Importance.csv",
        "Gradient Boosting": "GB_SHAP_Feature_Importance.csv"
    }

    importance_path = SHAP_DIR / importance_files[selected_model]

    if importance_path.exists():

        importance = pd.read_csv(importance_path)

        st.dataframe(
            importance,
            use_container_width=True,
            hide_index=True
        )

        if (
            "Feature" in importance.columns
            and "Mean_Absolute_SHAP" in importance.columns
        ):
            importance = importance.sort_values(
                "Mean_Absolute_SHAP",
                ascending=True
            )

            fig = px.bar(
                importance.tail(12),
                x="Mean_Absolute_SHAP",
                y="Feature",
                orientation="h",
                title=f"{selected_model} — Feature Importance"
            )

            st.plotly_chart(fig, use_container_width=True)

    else:
        st.warning("Feature importance CSV was not found.")

    st.info(
        "SHAP explains model behaviour and feature contributions. "
        "It does not establish causality."
    )

# --------------------------------------------------
# METHODOLOGY AND LIMITATIONS
# --------------------------------------------------

elif section == "Methodology & Limitations":

    st.header("Methodology")

    st.subheader("Target Definition")

    st.write(
        """
        CKD_Pattern = 1 when either:
        - eGFR is below 60 mL/min/1.73m², OR
        - ACR is at least 30 mg/g.

        Otherwise, CKD_Pattern = 0.
        """
    )

    st.subheader("Machine Learning Models")

    st.write(
        """
        - Logistic Regression
        - Random Forest
        - Gradient Boosting
        """
    )

    st.subheader("Evaluation")

    st.write(
        """
        - Stratified train, validation and test split
        - Preprocessing fitted using training data
        - Final evaluation on the held-out test set
        - PR-AUC, ROC-AUC, precision, recall and F1-score
        - Confusion matrix analysis
        - SHAP explainability
        """
    )

    st.subheader("Important Limitations")

    st.warning(
        """
        1. The target represents a one-time kidney marker pattern,
           not a clinically confirmed CKD diagnosis.

        2. A single NHANES examination cannot establish chronicity
           of kidney abnormalities.

        3. Positive-class recall is low at the default 0.5 threshold.

        4. SHAP values describe model predictions, not causal effects.

        5. The models are research prototypes and are not intended
           for clinical diagnosis or screening.
        """
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "CKD Explainable AI Research Project | NHANES 2021–2023"
)

st.caption(
    "Developed for academic and research purposes. "
    "Not intended for clinical decision-making."
)
