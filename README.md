# Explainable AI for Chronic Kidney Disease (CKD) Classification

## 1. Project Overview

This project explores Machine Learning and Explainable Artificial Intelligence (XAI) techniques to classify patterns associated with Chronic Kidney Disease (CKD) using publicly available health data from the CDC National Health and Nutrition Examination Survey (NHANES).

The project focuses on classification performance, model interpretability, and the limitations of using cross-sectional health data.

## 2. Research Question

How effectively can machine learning models classify CKD-associated patterns from public health data, and how can Explainable AI methods help interpret their predictions?

## 3. Objectives

- Collect and preprocess publicly available NHANES data.
- Calculate kidney-related health indicators.
- Define a CKD-associated marker classification target.
- Perform exploratory data analysis.
- Develop and compare machine learning classification models.
- Evaluate model performance on an independent test set.
- Apply SHAP to understand model predictions.
- Examine model limitations and reliability.

## 4. Dataset

**Source:** CDC National Health and Nutrition Examination Survey (NHANES), August 2021–August 2023.

Website: https://www.cdc.gov/nchs/nhanes/

The study uses adult participants aged 18 years and above with complete kidney-related measurements.

- Total merged records: 11,933
- Eligible adult participants with complete kidney measurements: 5,552
- Positive CKD-associated marker patterns: 949
- Negative CKD-associated marker patterns: 4,603

## 5. Target Definition

The classification target is `CKD_Pattern`.

A participant is classified as positive when either:

- Estimated glomerular filtration rate (eGFR) is below 60 mL/min/1.73 m², OR
- Urine albumin-to-creatinine ratio (ACR) is at least 30 mg/g.

Otherwise, the participant is classified as negative.

**Important:** This represents a single-measurement CKD-associated marker pattern. It does not establish a clinical CKD diagnosis, which requires evidence of persistence or other qualifying clinical findings.

## 6. Machine Learning Models

Three classification algorithms were developed:

- Logistic Regression
- Random Forest
- Gradient Boosting

The dataset was divided into stratified training, validation, and test sets:

| Dataset | Samples |
|---|---:|
| Training | 3,886 |
| Validation | 832 |
| Testing | 834 |

Preprocessing steps included missing-value imputation, categorical encoding, and numerical feature scaling. Preprocessing parameters were fitted using training data.

## 7. Final Model Evaluation

The following results were obtained on the independent test set using the default classification threshold of 0.5.

| Model | PR-AUC | ROC-AUC | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 0.4395 | 0.7733 | 0.8357 | 0.5789 | 0.1538 | 0.2431 |
| Random Forest | 0.4085 | 0.7572 | 0.8321 | 0.5254 | 0.2168 | 0.3069 |
| Gradient Boosting | **0.4715** | **0.7736** | **0.8405** | **0.6471** | 0.1538 | 0.2486 |

Gradient Boosting achieved the highest PR-AUC, while Random Forest achieved the highest recall and F1-score.

All models showed relatively low sensitivity at the default threshold, indicating that many positive cases were missed.

## 8. Explainable AI (SHAP)

SHAP (SHapley Additive exPlanations) was used to examine model predictions and feature contributions.

The analysis identified the following consistently influential features across the three models:

1. `BPQ020`
2. `BPQ101D`
3. `INDFMPIR`

These represent self-reported hypertension status, cholesterol-lowering medication use, and family income-to-poverty ratio, respectively.

SHAP explanations describe model behaviour and feature contributions; they do not establish causal relationships.

## 9. Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- SHAP
- Google Colab
- Git and GitHub

## 10. Project Structure

```text
Project_01_CKD_Explainable_AI/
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
│
└── README.md
```

## 11. Limitations

- NHANES is cross-sectional data.
- A single measurement cannot establish persistent CKD.
- The target represents CKD-associated marker patterns rather than confirmed clinical diagnoses.
- The positive class is less frequent than the negative class.
- Model sensitivity was low at the default classification threshold.
- SHAP feature importance does not imply causation.
- The findings should not be interpreted as clinical screening or diagnostic recommendations.

## 12. Project Status

Core data preparation, model development, validation, final test evaluation, and SHAP analysis have been completed.

Final documentation and GitHub organization are in progress.

## 13. Disclaimer

This project is developed for educational and research purposes only. It is not a clinical diagnostic tool and must not be used to make medical decisions.