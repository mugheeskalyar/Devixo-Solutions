# Laptop Data Analysis & Visualization

## 1. Project Title

**Laptop Data Analysis & Visualization using Python**

**Organization:** Devixo Solutions  
**Program:** AI/ML Internship Program  
**Task:** Task 01 – Python Programming, Data Analysis & Visualization

## 2. Project Objective

The objective of this project is to analyze a laptop dataset using Python and perform data cleaning, preprocessing, Exploratory Data Analysis (EDA), statistical analysis, and data visualization.

The project aims to identify meaningful patterns in laptop specifications and pricing. An interactive dashboard was also developed using Streamlit to make dataset exploration easier and more user-friendly.

## 3. Dataset Description

The project uses a Laptop Dataset containing information about different laptop models, manufacturers, hardware specifications, operating systems, and prices.

The dataset contains **1,303 records and 13 columns**.

### Dataset Features

| Column | Description |
|---|---|
| laptop_id | Laptop record identifier |
| company | Laptop manufacturer |
| product | Laptop product or model |
| type_name | Laptop category |
| inches | Screen size |
| screen_resolution | Display resolution |
| cpu | Processor information |
| ram | RAM capacity |
| memory | Storage information |
| gpu | Graphics processing unit |
| operating_system | Installed operating system |
| weight | Laptop weight |
| price_euros | Laptop price in Euros |

## 4. Dataset Source

The dataset was obtained from the Hugging Face Datasets platform.

**Dataset Repository:** https://huggingface.co/datasets/WS12-11/laptop

The dataset was downloaded and processed using Python and Pandas.

## 5. Technologies Used

- Python
- Jupyter Notebook
- Visual Studio Code
- Streamlit
- Git and GitHub

## 6. Libraries Used

- **Pandas:** Data loading, manipulation, and cleaning.
- **NumPy:** Numerical operations.
- **Matplotlib:** Data visualization.
- **Seaborn:** Statistical data visualization.
- **Plotly:** Interactive charts and visualizations.
- **Streamlit:** Interactive dashboard development.

## 7. Project Workflow

The project followed these steps:

1. Dataset acquisition from Hugging Face.
2. Loading the dataset using Pandas.
3. Dataset inspection and understanding.
4. Identifying missing values and duplicate records.
5. Data cleaning and preprocessing.
6. Converting relevant columns into appropriate data types.
7. Performing Exploratory Data Analysis (EDA).
8. Calculating descriptive statistics.
9. Creating 10 data visualizations.
10. Extracting meaningful findings and insights.
11. Developing an interactive Streamlit dashboard.
12. Saving the cleaned dataset and generated visualizations.

## 8. Major Findings

The following findings were obtained from the analyzed dataset:

| Metric | Result |
|---|---:|
| Total Records | 1,303 |
| Total Columns | 13 |
| Valid Price Records | 1,303 |
| Average Laptop Price | €1,123.69 |
| Median Laptop Price | €977.00 |
| Minimum Laptop Price | €174.00 |
| Maximum Laptop Price | €6,099.00 |

Additional analysis was performed to explore:

- Laptop price distribution.
- Average prices across manufacturers.
- Laptop category distribution.
- Relationship between RAM and price.
- Screen size and average price.
- Price variations across laptop categories.
- Correlations between numerical features.

## 9. Data Visualizations

The project includes the following 10 visualizations:

1. Laptop Price Distribution.
2. Average Price by Company.
3. Laptop Type Distribution.
4. RAM vs Price.
5. Average Price by Screen Size.
6. Price Distribution by Laptop Type.
7. Correlation Heatmap.
8. Laptop Count by Company.
9. Numerical Features Pair Plot.
10. Price Violin Plot.

All generated graphs are available in the `Visualizations` directory.

## 10. Interactive Streamlit Dashboard

An interactive dashboard was developed to explore laptop data.

### Dashboard Features

- Dataset overview.
- Total records and columns.
- Important pricing KPIs.
- Company filters.
- Laptop type filters.
- Operating system filters.
- Price range filters.
- RAM filters.
- Interactive charts.
- Statistical summaries.
- Correlation visualization.
- Key insights.
- Filtered dataset display.
- CSV download option.

## 11. How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/mugheeskalyar/Devixo-Solutions.git
```

### Step 2: Navigate to the Project Directory

```bash
cd "Devixo-Solutions/Task One"
```

### Step 3: Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate
```

### Step 5: Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn plotly streamlit jupyter
```

### Step 6: Run the Streamlit Dashboard

```bash
python -m streamlit run app.py
```

### Step 7: Open the Dashboard

Open the following address in your browser:

http://localhost:8501

**Note:** Make sure the cleaned dataset is available at the path expected by `app.py` before running the dashboard.

## 12. Project Structure

```text
Task One/
│
├── Dataset/
│   ├── laptop_dataset.csv
│   └── laptop_dataset_cleaned.csv
│
├── Implementations/
│   └── Screenshots
│
├── Notebook/
│   └── DatasetHandling.ipynb
│
├── Visualizations/
│   ├── 01_price_histogram.png
│   ├── 02_company_average_price.png
│   ├── 03_laptop_type_pie.png
│   ├── 04_ram_vs_price_scatter.png
│   ├── 05_screen_size_line_chart.png
│   ├── 06_price_boxplot.png
│   ├── 07_correlation_heatmap.png
│   ├── 08_company_countplot.png
│   ├── 09_numerical_features_pairplot.png
│   └── 10_price_violin_plot.png
│
└── app.py
```

## 13. Student / Author Information

**Name:** Muhammad Mughees  
**Organization:** Devixo Solutions  
**Program:** AI/ML Internship Program  
**Internship Domain:** Artificial Intelligence & Machine Learning (AI/ML)  
**Task:** Task 01 – Python Programming, Data Analysis & Visualization

