
# Activity 4 — Evaluation Evidence

**Course:** Knowledge Management Systems and Technologies  
**Project:** Nexo IT Services — Information Retrieval System

## Overview

This folder contains the evidence collected during Activity 4 to evaluate the document recommendation system developed in Activity 3.

We used the same 30-document corpus and tested the following query:

> VPN connection fails after password change

The goal was to compare the system's Top-5 recommendations against the documents considered relevant to the query, calculate the evaluation metrics, and identify retrieval errors.

## Evidence Files

| File | Description |
| --- | --- |
| `browser_evaluation.png` | Screenshot of the Nexo evaluation dashboard showing the metrics, confusion matrix, and error analysis. |
| `confusion_matrix.png` | Confusion matrix generated in Python showing the correct and incorrect retrieval predictions. |
| `performance.png` | Bar chart comparing Precision, Recall, and F1-score. |
| `execution.log` | Execution log containing the ground-truth labels, system predictions, and calculated metrics. |
| `validation.csv` | Validation table containing the relevance labels and retrieval outcomes for all 30 documents. |

## Evaluation Results

| Metric | Result |
| --- | ---: |
| Precision@5 | 0.80 |
| Recall@5 | 0.80 |
| F1@5 | 0.80 |

The system retrieved four of the five relevant documents. It also included one irrelevant document and missed one relevant document.

### Confusion Matrix Results

| Actual / Predicted | Not Relevant | Relevant |
| --- | ---: | ---: |
| Not Relevant | 24 | 1 |
| Relevant | 1 | 4 |

- **True Positives (4):** Relevant documents correctly retrieved.
- **False Positives (1):** DOC005, a training document without recovery instructions.
- **False Negatives (1):** DOC026, a relevant recovery procedure that was not retrieved.
- **True Negatives (24):** Irrelevant documents correctly excluded.

## Visual Evidence

### 1. Nexo Evaluation Dashboard

The following screenshot shows the evaluation results displayed in the Nexo web interface.

![Nexo Evaluation Dashboard](browser_evaluation.png)

### 2. Confusion Matrix

This visualization shows how the system's predictions compare with the actual relevance labels.

![Confusion Matrix](confusion_matrix.png)

### 3. Performance Metrics

This chart displays the three evaluation metrics calculated using scikit-learn.

![Precision, Recall, and F1-score](performance.png)

## Execution and Validation

The evaluation was performed using `evaluate.py`, available in the main Activity 4 folder.

To reproduce the results, run:

```bash
python evaluate.py
```

The script uses scikit-learn to calculate Precision, Recall, F1-score, and the confusion matrix. Matplotlib is used to generate the charts.

The `execution.log` file records the results, while `validation.csv` contains the information used to evaluate each document.

## Conclusion

The evidence shows that the recommendation system achieved 80% Precision, Recall, and F1-score for the selected query.

Although the system retrieved most of the relevant documents, the results also show that keyword similarity does not always guarantee useful recommendations.

These findings help us understand where the system performs well and what could be improved to make information retrieval more reliable for organizational use.
