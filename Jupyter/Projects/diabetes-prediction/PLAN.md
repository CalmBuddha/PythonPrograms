# Diabetes Prediction Using Machine Learning — Notebook Plan

## Summary

Create `Diabetes_Prediction_Using_Machine_Learning.ipynb`, an executable, academic-quality notebook using `diabetes_prediction_dataset.csv`. It will use a leakage-safe Random Forest pipeline, EDA, recall-focused tuning, and data-driven interpretations throughout.

## Implementation Changes

- Start with project introduction, problem statement, objective, dataset context, and brief “Viva / Interview Point” callouts.
- Profile the actual dataset: 100,000 rows; predictors `gender`, `age`, `hypertension`, `heart_disease`, `smoking_history`, `bmi`, `HbA1c_level`, and `blood_glucose_level`; target `diabetes`. Include head, shape, columns, dtypes, descriptive statistics, unique counts/values, missing values, duplicates, and target distribution.
- Document feature meanings where clear, categorizing `gender` and `smoking_history` as categorical and the remaining predictors as numeric/binary.
- Clean data by confirming zero missing values; remove only exact duplicate rows with an explicit rationale; retain valid repeated feature patterns and medically unusual but plausible values. Re-run key quality checks after cleaning.
- Build focused EDA: target count and percentage chart, numeric distributions and diabetes-group boxplots, categorical feature-versus-target charts, and a numeric correlation heatmap. Each visualization will have a concise computed interpretation.
- Use an 80/20 stratified train/test split with `random_state=42`. Explicitly explain features versus target, stratification, test-set isolation, and data leakage.
- Use a `ColumnTransformer` inside a `Pipeline`: `OneHotEncoder(handle_unknown="ignore")` for `gender` and `smoking_history`; pass numeric features through without scaling, explaining why scaling is unnecessary for tree-based Random Forest.
- Train a sensible unweighted Random Forest baseline, using training-only stratified cross-validation for its initial assessment so the test set remains untouched.
- Treat the observed 8.5% positive class as meaningful imbalance, but do not use SMOTE. Instead, tune Random Forest class weights alongside tree parameters using `RandomizedSearchCV` with stratified 3-fold CV and recall as the selection metric. Search remains entirely within training data.
- Evaluate both baseline and tuned pipelines once on the untouched test set using accuracy, precision, recall, F1, classification report, confusion matrix, ROC curve, and ROC-AUC. Present a comparison table and select the tuned model as final only when it improves the recall-focused objective.
- Retrieve transformed one-hot feature names correctly and plot final-model feature importances. Explain that importance is predictive contribution, not medical causation.
- End with a data-driven discussion of false positives/negatives, strengths, limitations, medical-validation disclaimer, future improvements, and conclusion suitable for a viva or portfolio.

## Test Plan

- Execute the notebook top-to-bottom in a clean kernel.
- Confirm all imports, dataset paths, variables, pipeline steps, plots, and feature-name extraction run without errors.
- Verify preprocessing is fit only on training folds/data; the test set is never used by cleaning decisions after splitting, tuning, or model selection.
- Confirm all reported counts, metrics, visual interpretations, best parameters, and conclusion values are calculated from the CSV rather than hard-coded.

## Assumptions

- The notebook and CSV remain in the same directory.
- Exact duplicate records are removed; no imputation or scaling is needed based on the inspected data.
- Recall is the primary tuning objective, reflecting the importance of reducing missed diabetic cases; precision, F1, and ROC-AUC remain central to interpretation.
- `random_state=42` is used wherever the API supports it.
