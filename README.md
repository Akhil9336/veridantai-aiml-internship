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

# Author Information

**Name:** Akhilesh Singh Yadav  
**Organization:** VeridantAI  
**Program:** AI & Machine Learning Internship  
**Duration:** 90 Days

This repository will be updated regularly with upcoming internship assignments and projects.