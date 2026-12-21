# VeridantAI – 90-Day AI & Machine Learning Internship

Welcome to my internship repository at VeridantAI.

This repository contains my daily assignments, practical implementations, experiments, and learning progress throughout the 90-day AI and Machine Learning internship.

# Day 01 – Internship Onboarding, Environment Setup & First ML Model

# 1. Objective

The objective of Day 1 was to set up the development environment, understand the Iris dataset, perform Exploratory Data Analysis (EDA), visualize the data, and build my first Machine Learning model.

# 2. Development Environment

- Python 3.12.16
- Visual Studio Code
- Anaconda / Conda Environment
- Git and GitHub
- Jupyter Notebook

# 3. Libraries Used

- NumPy – Numerical computations
- Pandas – Data manipulation and analysis
- Matplotlib – Data visualization
- Seaborn – Statistical visualization
- Scikit-learn – Machine Learning
- Jupyter – Interactive development

# 4. Dataset Information

**Dataset:** Iris Flower Dataset

- Total samples: 150
- Input features: 4
- Target classes: 3

The dataset contains measurements of three Iris flower species: Setosa, Versicolor, and Virginica.

# 5. Exploratory Data Analysis (EDA)

Performed the following operations:

- Loaded the Iris dataset using Scikit-learn.
- Checked the dataset shape.
- Generated statistical summaries using describe().
- Checked missing values.
- Explored relationships between flower measurements.

# 6. Data Visualization

Created a scatter plot to understand the relationship between petal length and petal width.

**Observations:**
- Iris Setosa forms a clearly separated cluster.
- Versicolor and Virginica show some overlapping measurements.
- Petal measurements are useful for distinguishing flower species.

# 7. Model Development

**Algorithm:** Logistic Regression

- Training data: 80%
- Testing data: 20%
- Training samples: 120
- Testing samples: 30

Trained the Logistic Regression model using Scikit-learn.

#8. Model Evaluation

**Test Accuracy: 96.67%**

The model correctly classified 29 out of 30 test samples.

The model was evaluated using:
- Accuracy
- Precision
- Recall
- F1-score
- Classification Report

# 9. Technologies Used

Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn, Jupyter Notebook, Git and GitHub.

## Repository Structure

```text
veridantai-aiml-internship/
│
├── day01_iris.ipynb
├── README.md
├── .gitignore
│
├── screenshots/
│   ├── environment_details.txt
│   ├── environment_setup.png
│   ├── iris_visualization.png
│   └── model_accuracy.png
│
└── docs/
    ├── Self_Assessment_and_90_Day_Goals.docx
    └── Self_Assessment_and_90_Day_Goals.pdf
```
## Day 2 – Titanic Dataset: Data Preprocessing and Exploratory Data Analysis

**Status:** In Progress

### Objective
Work with the Titanic dataset to understand the data, handle missing values, perform exploratory data analysis (EDA), and build initial machine learning models to predict passenger survival.

### Work Completed
- Loaded and explored the Titanic dataset.
- Checked dataset dimensions, column information, and missing values.
- Analysed duplicate records.
- Performed data cleaning and preprocessing.
- Explored survival patterns based on passenger gender, ticket class, age, and fare.
- Created visualisations to understand relationships between passenger features and survival.
- Trained Logistic Regression and Decision Tree classification models.
- Evaluated model performance using accuracy and 5-fold cross-validation.

### Model Evaluation

| Model | Test Accuracy | 5-Fold CV Mean |
|---|---:|---:|
| Logistic Regression | 80.45% | 79.64% |
| Decision Tree | 82.12% | 77.26% |

Logistic Regression was considered more consistent based on its higher mean cross-validation score.

### EDA Observations
- Overall passenger survival rate was approximately 38.38%.
- Female survival rate was approximately 74.20%, compared with 18.89% for males.
- First-class passengers had a survival rate of approximately 62.96%.
- Second-class passengers had a survival rate of approximately 47.28%.
- Third-class passengers had a survival rate of approximately 24.24%.

### Remaining Work
- Complete and verify all required Day 2 analysis.
- Review missing-value handling decisions.
- Verify that all required EDA visualisations and numerical insights are included.
- Finalise model evaluation, confusion matrix, and conclusions.

### Notebook
`day02_titanic.ipynb`


## Day 3 – Titanic Feature Engineering & Hyperparameter Tuning

### Project Overview

Enhanced the Titanic survival prediction project using feature engineering, leakage-safe preprocessing, cross-validation, and hyperparameter tuning.

### Models and Results

| Model | CV Mean | CV Std | Test Accuracy | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 80.76% | 2.21% | 82.68% | 75.59% | 0.8599 |
| Tuned Decision Tree | 82.87% | 1.59% | 77.65% | 67.74% | 0.7910 |
| Tuned Random Forest | 83.29% | 2.32% | 81.01% | 73.44% | 0.8377 |

### Best Model

Tuned Random Forest was selected based on its highest mean cross-validation accuracy of 83.29%.

### Feature Engineering

- `family_size`: Total family members travelling together.
- `is_alone`: Indicates whether a passenger travelled alone.
- `fare_per_person`: Fare divided by family size.
- `age_group`: Categorizes passengers by age.

### Hyperparameter Tuning

GridSearchCV was applied to Random Forest and Decision Tree using stratified 5-fold cross-validation.

### Model Evaluation

Evaluated models using accuracy, precision, recall, F1-score, ROC-AUC, and ROC curves.

### Final Model Selection

Tuned Random Forest was selected based on its highest mean 5-fold cross-validation accuracy of 83.29%, with a standard deviation of 2.32%.

Although Logistic Regression achieved higher test accuracy and ROC-AUC, Random Forest had the strongest average cross-validation performance. Therefore, the final model selection followed the cross-validation-based evaluation criterion.

### Model Deployment

- Saved the trained pipeline as `titanic_model.joblib`.
- Implemented `predict_passenger()` to predict passenger survival probability.
- Demonstrated predictions using two sample passenger records.

### Notebook

[Day 3 – Titanic Feature Engineering, Random Forest & Hyperparameter Tuning](day03_titanic_tuning.ipynb)

# Day 4 – California Housing Price Prediction

## Project Overview

Developed a Machine Learning Regression Model to predict median house values using the California Housing dataset from Scikit-learn.

The project includes Exploratory Data Analysis (EDA), feature engineering, regression model comparison, hyperparameter tuning, model evaluation, feature importance analysis, and model deployment preparation.

## 1. Dataset Information

- **Dataset:** California Housing Dataset
- **Source:** `sklearn.datasets.fetch_california_housing(as_frame=True)`
- **Total Records:** 20,640
- **Original Features:** 8
- **Target Variable:** `MedHouseVal`
- **Training Data:** 80% (16,512 records)
- **Testing Data:** 20% (4,128 records)
- **Random State:** 42

## 2. Exploratory Data Analysis (EDA)

Performed the following analysis:

- Checked dataset shape, data types, missing values and duplicates.
- Analyzed feature and target distributions.
- Visualized the distribution of median house values.
- Created a correlation heatmap.
- Analyzed the correlation of individual features with the target variable.
- Identified five numerical insights from the dataset.

### Key EDA Findings

- Mean median house value: approximately 2.0686.
- Median house value: approximately 1.797.
- Maximum target value: approximately 5.0.
- Strongest positive correlation: `MedInc` (0.6881).
- Strongest negative correlation: `Latitude` (-0.1442).

## 3. Feature Engineering

Created three additional features:

| Engineered Feature | Description |
|---|---|
| `rooms_per_household` | Average number of rooms per household member. |
| `bedrooms_ratio` | Ratio of average bedrooms to average rooms. |
| `population_per_household` | Average population per household member. |

Used a Scikit-learn Pipeline containing median imputation, StandardScaler and the regression model to maintain a consistent preprocessing workflow without test-data leakage.

## 4. Regression Models and Cross-Validation

Compared four regression algorithms using 5-fold KFold cross-validation.

| Model | CV RMSE Mean | CV RMSE Std | CV R² Mean | CV R² Std |
|---|---:|---:|---:|---:|
| Linear Regression | 0.674 | 0.016 | 0.659 | 0.018 |
| Ridge Regression | 0.674 | 0.016 | 0.659 | 0.018 |
| Random Forest | 0.513 | 0.011 | 0.803 | 0.006 |
| Gradient Boosting | 0.529 | 0.014 | 0.791 | 0.009 |

**Initial Best Model:** Random Forest Regressor.

## 5. Hyperparameter Tuning

Applied RandomizedSearchCV to optimize the Random Forest Regressor.

- Number of parameter combinations: 20
- Cross-validation folds: 5
- Best CV RMSE: 0.5118
- Best CV RMSE Standard Deviation: 0.0118

### Best Hyperparameters

| Hyperparameter | Value |
|---|---:|
| `n_estimators` | 150 |
| `max_depth` | 25 |
| `min_samples_split` | 2 |
| `min_samples_leaf` | 1 |
| `max_features` | 1.0 |

## 6. Final Model Evaluation

The tuned Random Forest model was evaluated on the unseen test dataset.

| Model | CV RMSE Mean | CV RMSE Std | Test RMSE | Test MAE | Test R² |
|---|---:|---:|---:|---:|---:|
| Linear Regression | 0.674 | 0.016 | 0.674 | 0.487 | 0.653 |
| Ridge Regression | 0.674 | 0.016 | 0.674 | 0.487 | 0.653 |
| Random Forest | 0.513 | 0.011 | 0.505 | 0.329 | 0.805 |
| Gradient Boosting | 0.529 | 0.014 | 0.538 | 0.367 | 0.779 |
| **Tuned Random Forest (Final)** | **0.5118** | **0.0118** | **0.5038** | **0.3285** | **0.8063** |

### Evaluation Visualizations

Generated the following visualizations:

1. Actual vs Predicted House Values.
2. Residual Distribution.
3. Residuals vs Predicted Values.
4. Top 10 Feature Importances.

## 7. Feature Importance Analysis

The feature importance analysis identified the following important predictive variables:

1. `MedInc` – Median income was the most influential feature.
2. `AveOccup` – Average household occupancy was the second most important feature.
3. `Longitude` and `Latitude` – Geographical location also contributed significantly.
4. `HouseAge` and engineered features provided additional predictive information.

These importance scores represent predictive contribution, not necessarily causal relationships.

## 8. Final Model Selection

Selected the Tuned Random Forest Regressor based on cross-validation performance.

Random Forest and Gradient Boosting had overlapping one-standard-deviation RMSE ranges. Random Forest was preferred because it achieved a lower mean RMSE and higher mean R².

The final model achieved a test R² of **0.8063**, demonstrating good predictive performance on unseen data.

## 9. Model Saving and Prediction

Saved the complete trained pipeline using Joblib:

`housing_model.joblib`

Implemented a reusable `predict_price()` function that:

- Accepts district-level housing features.
- Automatically calculates the three engineered features.
- Uses the saved pipeline to predict median house values.
- Returns the predicted value and its approximate USD equivalent.

Tested the prediction function with two example inputs.

## 10. Project Files

| File | Description |
|---|---|
| `day04_housing_regression.ipynb` | Complete Day 4 Jupyter Notebook |
| `housing_model.joblib` | Saved tuned Random Forest pipeline |

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib
- Jupyter Notebook
- Git and GitHub

## Conclusion

Successfully developed and evaluated a California Housing Price Prediction model using multiple regression algorithms.

The Tuned Random Forest Regressor achieved a test RMSE of **0.5038**, MAE of **0.3285**, and R² of **0.8063**.

This project demonstrates the complete machine learning workflow, from data exploration and feature engineering to model optimization, evaluation, and saving a reusable prediction pipeline.

# Author Information

**Name:** Akhilesh Singh Yadav  
**Organization:** VeridantAI  
**Program:** AI & Machine Learning Internship  
**Duration:** 90 Days

This repository will be updated regularly with upcoming internship assignments and projects.