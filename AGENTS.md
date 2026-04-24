# AGENTS.md

This file provides essential instructions for AI coding agents working in this repository. It summarizes conventions, architecture, and project-specific details to help agents be immediately productive.

## Project Overview
- **Purpose:** Predict customer churn using a machine learning model trained on the IBM Telco Customer Churn dataset.
- **Main script:** [model/train_model.py](model/train_model.py)
- **Artifacts:** Trained model and scaler are saved as `model/churn_model.pkl` and `model/scaler.pkl`.

## Key Conventions
- **Data Source:** The dataset is loaded directly from a public URL in the training script.
- **Preprocessing:**
  - Target column: `Churn` (mapped to 1/0)
  - Only numeric columns are used after conversion.
  - Missing values are dropped.
- **Model:** RandomForestClassifier from scikit-learn.
- **Scaler:** StandardScaler is used for feature scaling.
- **Output:**
  - Model and scaler are saved in the `model/` directory.
  - Feature names are not explicitly saved (consider adding if needed).

## Build/Run Instructions
- No explicit build step; run training with:
  ```bash
  python model/train_model.py
  ```
- Ensure all dependencies in `requirements.txt` are installed (currently empty; add as needed).

## Documentation
- [README.md](README.md) exists but is currently empty. Add project description and usage instructions there.

## Recommendations for Agents
- If adding UI or documentation, follow minimal and readable font conventions. For "small font" or other style requests, clarify requirements with the user, as no UI code currently exists.
- Link to documentation rather than duplicating content.
- Update `requirements.txt` with any new dependencies.
- If you add a frontend or API, document endpoints and usage here.

---

This file should be updated as the project evolves to reflect new conventions, scripts, or architecture changes.
