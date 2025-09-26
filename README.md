📊 CORD-19 Data Explorer

A simple data analysis and visualization project using the CORD-19 dataset (metadata.csv).
This project demonstrates the basic data science workflow (loading, cleaning, analyzing, and visualizing data) and builds an interactive Streamlit web app to explore COVID-19 research papers.

📌 Project Structure
Frameworks_Assignment/
│
├── metadata.csv              # Dataset (CORD-19 metadata)
├── cord19_analysis.ipynb     # Jupyter notebook for data analysis & exploration
├── app.py                    # Streamlit app for interactive visualization
└── README.md                 # Project documentation

🚀 Features

Data Loading & Cleaning

Load metadata.csv using Pandas

Handle missing values

Convert publish_time to datetime & extract year

Data Analysis

Count publications by year

Identify top journals publishing COVID-19 research

Explore frequent words in paper titles

Visualizations

Bar chart of publications per year

Top publishing journals

Word cloud of paper titles

Streamlit App

Displays a sample of the dataset

Interactive year range slider

Charts for publications by year & journals

Simple, user-friendly interface

🛠️ Installation

Clone this repository:

git clone https://github.com/<your-username>/Frameworks_Assignment.git
cd Frameworks_Assignment


Install dependencies:

pip install pandas matplotlib seaborn streamlit wordcloud

▶️ Usage
Run the Jupyter Notebook

Open and run the analysis notebook:

jupyter notebook cord19_analysis.ipynb

Run the Streamlit App
python -m streamlit run app.py


Then open the app in your browser (default: http://localhost:8501
)

📈 Example Outputs

Number of publications by year (bar chart)

Top journals contributing COVID-19 research (bar chart)

Word cloud from paper titles

✨ Learning Outcomes

By completing this assignment, I practiced:

Loading and exploring a real-world dataset

Performing basic data cleaning and preparation

Creating visualizations with Matplotlib/Seaborn

Building an interactive dashboard using Streamlit

Documenting and organizing a project with GitHub

📂 Dataset

This project uses the metadata.csv file from the CORD-19 Research Challenge
 hosted on Kaggle.