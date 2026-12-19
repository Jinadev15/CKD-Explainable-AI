# Explainable AI for Chronic Kidney Disease (CKD) Classification

<p align="center">
  <strong>Machine Learning | Explainable AI | Healthcare Analytics</strong>
</p>

---

## 1. Project Overview

This project explores Machine Learning and Explainable Artificial Intelligence (XAI) techniques to classify patterns associated with Chronic Kidney Disease (CKD) using publicly available health data from the CDC National Health and Nutrition Examination Survey (NHANES).

The project focuses on classification performance, model interpretability, and the limitations of using cross-sectional health data.

## 2. Interactive Dashboard

An interactive dashboard was developed using Streamlit to explore model performance, confusion matrices, and SHAP-based explainability.

**[🚀 Launch Live Dashboard](YOUR_STREAMLIT_APP_URL)**

### Dashboard Preview

![CKD Explainable AI Dashboard](dashboard/dashboard_preview.png)

### Dashboard Features

- Interactive model performance comparisons.
- PR-AUC, ROC-AUC and other evaluation metrics.
- Model-specific confusion matrix visualizations.
- SHAP summary plots and feature importance.
- Research methodology and project limitations.

*The live dashboard will be available after deployment.*

## 3. Research Question

How effectively can machine learning models classify CKD-associated patterns from public health data, and how can Explainable AI methods help interpret their predictions?

## 4. Objectives

- Collect and preprocess publicly available NHANES data.
- Calculate kidney-related health indicators.
- Define a CKD-associated marker classification target.
- Perform exploratory data analysis.
- Develop and compare machine learning classification models.
- Evaluate model performance on an independent test set.
- Apply SHAP to understand model predictions.
- Examine model limitations and reliability.

## 5. Dataset

**Source:** CDC National Health and Nutrition Examination Survey (NHANES), August 2021–August 2023.

**Website:** https://www.cdc.gov/nchs/nhanes/

The study uses adult participants aged 18 years and above with complete kidney-related measurements.

| Dataset Information | Count |
|---|---:|
| Total merged records | 11,933 |
| Eligible adults with complete kidney measurements | 5,552 |
| Positive CKD-associated marker patterns | 949 |
| Negative CKD-associated marker patterns | 4,603 |

## 6. Target Definition

The classification target is `CKD_Pattern`.

A participant is classified as positive when either:

- Estimated glomerular filtration rate (eGFR) is below 60 mL/min/1.73 m², OR
- Urine albumin-to-creatinine ratio (ACR) is at least 30 mg/g.

Otherwise, the participant is classified as negative.

**Important:** This represents a single-measurement CKD-associated marker pattern. It does not establish a clinical CKD diagnosis, which requires evidence of persistence or other qualifying clinical findings.

## 7. Machine Learning Models

Three classification algorithms were developed:

- Logistic Regression
- Random Forest
- Gradient Boosting

The dataset was divided into stratified training, validation, and test sets.

| Dataset | Samples |
|---|---:|
| Training | 3,886 |
| Validation | 832 |
| Testing | 834 |

Preprocessing steps included missing-value imputation, categorical encoding, and numerical feature scaling. Preprocessing parameters were fitted using training data.

## 8. Final Model Evaluation

The following results were obtained on the independent test set using the default classification threshold of 0.5.

| Model | PR-AUC | ROC-AUC | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 0.4395 | 0.7733 | 0.8357 | 0.5789 | 0.1538 | 0.2431 |
| Random Forest | 0.4085 | 0.7572 | 0.8321 | 0.5254 | 0.2168 | 0.3069 |
| Gradient Boosting | **0.4715** | **0.7736** | **0.8405** | **0.6471** | 0.1538 | 0.2486 |

### Key Findings

- Gradient Boosting achieved the highest PR-AUC (0.4715).
- Gradient Boosting achieved the highest ROC-AUC (0.7736), narrowly ahead of Logistic Regression.
- Random Forest achieved the highest recall (0.2168) and F1-score (0.3069).
- All models showed relatively low positive-class recall at the default threshold.

These findings indicate that many positive cases were missed.

## 9. Explainable AI (SHAP)

SHAP (SHapley Additive exPlanations) was used to examine model predictions and feature contributions.

The analysis identified the following consistently influential features across the three models:

1. `BPQ020`
2. `BPQ101D`
3. `INDFMPIR`

These represent:

- `BPQ020`: Self-reported hypertension status.
- `BPQ101D`: Cholesterol-lowering medication use.
- `INDFMPIR`: Family income-to-poverty ratio.

SHAP explanations describe model behaviour and feature contributions; they do not establish causal relationships.

## 10. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- SHAP
- Streamlit
- Plotly
- Google Colab
- Git and GitHub

## 11. Project Structure

```text
Project_01_CKD_Explainable_AI/
│
├── dashboard/
│   ├── app.py
│   └── dashboard_preview.png
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── src/
│
├── models/
│
├── outputs/
│   ├── CKD_Final_Results/
│   └── CKD_SHAP_Stage15_Backup_COMPLETE/
│
├── reports/
│
├── README.md
├── requirements.txt
└── .gitignore
```

## 12. Limitations

- NHANES is cross-sectional data.
- A single measurement cannot establish persistent CKD.
- The target represents CKD-associated marker patterns rather than confirmed clinical diagnoses.
- The positive class is less frequent than the negative class.
- Model sensitivity was low at the default classification threshold.
- SHAP feature importance does not imply causation.
- The findings should not be interpreted as clinical screening or diagnostic recommendations.

## 13. Project Status

Core project stages completed:

- NHANES data collection and integration.
- Data cleaning and preprocessing.
- Kidney marker calculation and target definition.
- Exploratory and statistical analysis.
- Machine learning model development.
- Validation and independent test evaluation.
- SHAP-based explainability.
- Interactive dashboard development.

Final documentation, GitHub organization, and public dashboard deployment are in progress.

## 14. Disclaimer

This project is developed for educational and research purposes only.

It is not a clinical diagnostic tool and must not be used to make medical decisions.
