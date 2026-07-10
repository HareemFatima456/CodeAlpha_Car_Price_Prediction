# Car Price Prediction using Machine Learning

## Project Overview

Car Price Prediction is a Machine Learning project that predicts the selling price of a used car based on various features such as the manufacturing year, present price, kilometers driven, fuel type, seller type, transmission type, and number of previous owners.

The project uses the **Linear Regression** algorithm to build a predictive model. Before training the model, the dataset is explored, cleaned, and preprocessed. Various visualizations are also created to understand the relationships between different features and car prices.

This project was developed as part of the **CodeAlpha Machine Learning Internship**.

# Objectives
The main objectives of this project are:

- Predict the selling price of a used car.
- Perform data exploration and preprocessing.
- Analyze the dataset using different visualizations.
- Train a Machine Learning regression model.
- Evaluate the model using performance metrics.
- Understand how different features affect car prices.

# Dataset
Dataset Name:
car data.csv

The dataset contains information about used cars including:
- Car Name
- Manufacturing Year
- Selling Price
- Present Price
- Driven Kilometers
- Fuel Type
- Selling Type
- Transmission
- Number of Owners

# Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- VS Code

# Python Libraries
The following libraries were used in this project:

- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn

# Project Workflow
The project follows these steps:

### 1. Import Required Libraries
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn


### 2. Load Dataset
The dataset is loaded using Pandas.

### 3. Data Exploration
The dataset is explored by checking:

- Dataset shape
- First five rows
- Dataset information
- Column names
- Missing values
- Duplicate rows
- Statistical summary

### 4. Data Cleaning
The following preprocessing steps are performed:

- Remove extra spaces from column names.
- Encode categorical variables into numerical values.
- Remove the Car_Name column since it is not required for prediction.

### 5. Feature Selection
The input features include:

- Year
- Present Price
- Driven Kilometers
- Fuel Type
- Selling Type
- Transmission
- Owner

The target variable is:
- Selling Price

### 6. Train-Test Spli
The dataset is divided into:

- 80% Training Data
- 20% Testing Data


### 7. Model Training
A **Linear Regression** model is trained using the training dataset.

### 8. Prediction
The trained model predicts the selling prices of cars using the testing dataset.

### 9. Model Evaluation
The model performance is evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- R² Score

### 10. Data Visualization
The following graphs are created:

- Actual vs Predicted Prices
- Histogram of Selling Prices
- Correlation Heatmap
- Scatter Plot (Present Price vs Selling Price)

# Model Performance

The Linear Regression model achieved the following results:

| Metric | Value |
|---------|-------|
| Mean Absolute Error (MAE) | 1.22 |
| Mean Squared Error (MSE) | 3.53 |
| R² Score | 0.8467 (84.67%) |

The model achieved approximately **84.67% accuracy**, indicating good predictive performance on the given dataset.

# Project Screenshots

Add screenshots of:

- Dataset Output
- Actual vs Predicted Graph
- Histogram
- Correlation Heatmap
- Scatter Plot
- Terminal Output

# Project Structure
Car Price Prediction
│
├── car data.csv
├── main.py
├── README.md
├── requirements.txt
├── Project_Report.docx
└── screenshots

# How to Run the Project

### Step 1
Clone the repository.
git clone <repository-link>

### Step 2
Navigate to the project folder.
cd Car-Price-Prediction

### Step 3
Install the required libraries.
pip install -r requirements.txt

### Step 4
Run the project.
python main.py

# Future Improvements

This project can be improved by:

- Using larger datasets.
- Applying advanced regression algorithms.
- Hyperparameter tuning.
- Feature engineering.
- Building a web application using Flask or Streamlit.
- Deploying the model online.

# Learning Outcomes

Through this project, I learned:

- Data preprocessing techniques.
- Exploratory Data Analysis (EDA).
- Data visualization using Matplotlib and Seaborn.
- Feature encoding.
- Train-test splitting.
- Linear Regression implementation.
- Model evaluation using regression metrics.
- Machine Learning workflow in Python.

# Author

Hareem Fatima

Data Science Intern
CodeAlpha Internship Program
This project is created for educational purposes as part of the CodeAlpha Machine Learning Internship.