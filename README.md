# ☄️ NASA Near-Earth Asteroids Analysis & Monitoring System

### Exploring Near-Earth Asteroids Through Data Science, Statistical Analysis, and Interactive Visualization

---

## 🌌 Project Overview

Near-Earth Asteroids (NEAs) are small celestial bodies whose orbits bring them relatively close to Earth's orbit. Studying their physical characteristics, close approaches, velocities, distances, and observation records is important for understanding and monitoring the near-Earth space environment.

This project uses **Data Science and Exploratory Data Analysis (EDA)** to investigate NASA Near-Earth Asteroid datasets, identify meaningful patterns, explore potentially hazardous asteroids, and develop a data-driven asteroid monitoring priority system.

The project transforms raw astronomical data into meaningful insights through data cleaning, feature engineering, statistical investigation, research-driven analysis, and interactive visualizations.

---

## 🎯 Problem Statement

NASA provides extensive information about Near-Earth Asteroids, including their physical properties, orbital characteristics, close approach information, and observation records.

However, raw astronomical datasets can be complex, contain missing values, require preprocessing, and involve multiple variables that need to be investigated together.

The main problem addressed in this project is:

**How can Data Science techniques be used to analyze Near-Earth Asteroids, identify important close-approach patterns, investigate potentially hazardous objects, and prioritize asteroids for further monitoring?**

The project aims to transform complex asteroid data into understandable findings that support data-driven exploration and monitoring.

---

## 🎯 Project Objectives

- Explore and understand NASA Near-Earth Asteroid datasets.
- Perform data inspection, cleaning, and preprocessing.
- Transform columns into meaningful analytical features.
- Combine multiple cleaned datasets into a consolidated dataset.
- Investigate asteroid distances, velocities, sizes, and close approaches.
- Analyze Potentially Hazardous Asteroids (PHAs).
- Examine observation records and data availability.
- Identify asteroids that deserve higher monitoring attention.
- Develop a custom asteroid monitoring priority score.
- Build interactive visualizations and a space-themed dashboard.
- Communicate research findings through a final report.

---

## 📊 Dataset Overview

The project uses NASA Near-Earth Asteroid data containing information about asteroid characteristics and close approaches.

### Major Data Categories

| Category | Information |
|---|---|
| Identification | Asteroid designation, full name, SPK ID |
| Close Approach | Approach date and related records |
| Distance | Distance in AU, kilometers, and lunar distances |
| Velocity | Relative velocity and other velocity measurements |
| Physical Properties | Diameter and absolute magnitude |
| Hazard Classification | Potentially Hazardous Asteroid (PHA) status |
| Observation Data | Number of observations and data arc |
| Orbital Information | Available orbital characteristics |

### Important Variables

- `designation`
- `full_name`
- `close_approach_date`
- `distance_au`
- `dist_km`
- `dist_lunar`
- `velocity_km_s`
- `absolute_magnitude`
- `pha`
- `n_observations`
- `data_arc_days`

*Note: The actual availability of variables may differ between individual source datasets and the final merged dataset.*

---

## 🔬 Project Workflow

The project follows a structured Data Science workflow.

### 1. General Data Inspection

- Examining dataset dimensions and structure.
- Identifying column names and data types.
- Checking missing values and duplicate records.
- Understanding the quality and limitations of the original datasets.

### 2. Data Cleaning and Preprocessing

- Handling missing and inconsistent values.
- Correcting data types.
- Transforming columns into appropriate formats.
- Creating useful analytical features.
- Preparing separate cleaned datasets.
- Saving the processed datasets.

### 3. Data Integration and Merging

- Combining the individually cleaned datasets.
- Identifying appropriate matching columns.
- Checking the merged dataset.
- Preparing a consolidated dataset for analysis.

### 4. Exploratory Data Analysis (EDA)

Investigating asteroid characteristics and identifying patterns through statistical summaries and visual exploration.

### 5. Advanced Research and Analysis

Developing research questions to investigate important aspects of Near-Earth Asteroids, their close approaches, physical properties, and observation records.

### 6. Data Visualization

Transforming analytical findings into meaningful charts, graphs, and visual representations.

### 7. Interactive Dashboard

Developing a Streamlit-based dashboard to present asteroid information and analytical findings through an interactive interface.

### 8. Final Documentation

Preparing project documentation, notebook PDFs, presentation materials, and a comprehensive final report.

---

## 🔍 Key Research Questions

The analysis investigates questions such as:

1. How do Near-Earth Asteroid close approaches vary over time?
2. How close do asteroids approach Earth in terms of lunar distance?
3. What are the velocity characteristics of approaching asteroids?
4. How do potentially hazardous asteroids differ from other asteroids?
5. What are the relationships between asteroid size, absolute magnitude, and distance?
6. Are potentially hazardous asteroids sufficiently observed?
7. How do observation counts and data arc lengths vary across asteroid categories?
8. Which asteroids should receive higher monitoring priority based on selected analytical indicators?

These questions guide the exploratory analysis, advanced research, and visualization stages.

---

## ⚠️ Asteroid Monitoring Priority Score

An additional analytical component of this project is a custom **Asteroid Monitoring Priority Score**.

The purpose of this score is to help identify asteroids that deserve greater attention for further investigation and monitoring.

It uses selected asteroid characteristics and analytical indicators to create a comparative priority ranking.

The score helps organize asteroids according to the project's monitoring criteria.

**Important:** This is a custom analytical prioritization method developed for this project. It is not an official NASA risk score, a collision probability, or a prediction that an asteroid will impact Earth.

---

## 📈 Data Visualization

The project uses visualizations to communicate important patterns and research findings.

The visualization work covers:

- Close approach trends.
- Asteroid distance distributions.
- Relative velocity analysis.
- Potentially Hazardous Asteroid comparisons.
- Physical characteristics and size distributions.
- Observation history and data quality.
- Monitoring priority rankings.

Visualizations are designed to make complex astronomical information easier to understand.

---

## 🛰️ Interactive Dashboard

The project also includes a Python-based interactive dashboard developed using Streamlit.

The dashboard is designed to provide an engaging way to explore the analysis and its findings.

### Dashboard Highlights

- Interactive asteroid exploration.
- Close approach analysis.
- Distance and velocity information.
- Potentially Hazardous Asteroid analysis.
- Monitoring priority insights.
- Interactive charts and visualizations.
- Space-inspired interface and design.

The dashboard acts as the interactive presentation layer of the project.

---

## 🛠️ Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive visualizations |
| Streamlit | Interactive dashboard |
| Jupyter Notebook | Data analysis and experimentation |
| Git & GitHub | Version control and project documentation |

---

## 📁 Repository Structure

```text
NASA_Near_Earth_Asteroids_Project/
│
├── README.md
│
├── 01_Project_Documentation/
│   ├── Project_Problem_Statement
│   ├── Project_Presentation
│   └── Data_Dictionary
│
├── 02_Raw_Data/
│   └── Original NASA Datasets
│
├── 03_Notebooks/
│   ├── Notebook_PDF/
│   ├── General_Inspection.ipynb
│   ├── Data_Cleaning.ipynb
│   ├── EDA.ipynb
│   └── Visualization.ipynb
│
├── 04_Cleaned_Data/
│   └── Individually Cleaned Datasets
│
├── 05_Merged_Data/
│   └── Final Merged Dataset
│
├── 06_Visualizations/
│   └── Charts and Graphs
│
├── 07_Dashboard/
│   ├── app.py
│   └── requirements.txt
│
└── 08_Final_Report/
    └── Final Project Report
```

---

## 🚀 Running the Dashboard

To run the interactive dashboard locally:

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd NASA_Near_Earth_Asteroids_Project
```

### 3. Install the required libraries

```bash
pip install pandas numpy matplotlib seaborn plotly streamlit
```

### 4. Run the dashboard

```bash
streamlit run 07_Dashboard/app.py
```

**Note:** Make sure the dashboard application and its required data files are organized in the correct locations before running the command.

---

## 📚 Project Documentation

The repository includes separate documentation and resources:

- Project problem statement.
- Project presentation.
- Data dictionary.
- Original datasets.
- Cleaned and merged datasets.
- Jupyter notebooks.
- PDF versions of notebooks.
- Data visualizations.
- Interactive dashboard.
- Final project report.

---

## 🌠 Project Goal

The ultimate goal of this project is to demonstrate how Data Science can transform raw astronomical information into meaningful insights.

By combining data preprocessing, exploratory analysis, statistical investigation, feature engineering, and interactive visualization, the project provides a structured approach to exploring Near-Earth Asteroids and identifying monitoring priorities.

**From raw astronomical data to meaningful space insights.**

---

## 👨‍💻 Author : Hasnain Habib

**Data Science Project**

NASA Near-Earth Asteroids Analysis & Monitoring System

*Exploring space through data, one asteroid at a time.*
