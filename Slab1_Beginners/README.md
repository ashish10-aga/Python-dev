# SLAB 1: FOR BEGINNERS

Complete Python projects demonstrating fundamental data analysis, machine learning, and numerical computing skills.

## Project 1: Data Analysis with Pandas and Matplotlib

### Description
Load CSV files, perform basic data analysis tasks, and create visualizations to understand data patterns and insights.

### Features
- ✓ Load data from CSV files
- ✓ Calculate statistics (mean, median, standard deviation)
- ✓ Data exploration and profiling
- ✓ Multiple visualizations:
  - Bar charts
  - Scatter plots
  - Line charts
  - Box plots
  - Pie charts
  - Heatmaps (correlation analysis)
- ✓ Insights and observations generation
- ✓ Export visualizations as high-resolution PNG

### Installation
```bash
pip install pandas matplotlib seaborn numpy
```

### Usage
```bash
python 1_data_analysis.py
```

### Key Insights
- Identifies highest and lowest values
- Shows regional performance metrics
- Analyzes correlations between variables
- Provides statistical summaries

---

## Project 2: Linear Regression for House Price Prediction

### Description
Build a machine learning model to predict house prices based on features like rooms, location, size, etc.

### Features
- ✓ Dataset creation/loading from CSV
- ✓ Data preprocessing and feature encoding
- ✓ Exploratory data analysis (EDA)
- ✓ Correlation analysis with heatmaps
- ✓ Train/test split (80/20)
- ✓ Feature scaling using StandardScaler
- ✓ Linear regression model training
- ✓ Model evaluation metrics:
  - Mean Absolute Error (MAE)
  - Root Mean Squared Error (RMSE)
  - R² Score
- ✓ Visualization of predictions vs actual values
- ✓ Interactive prediction interface

### Installation
```bash
pip install pandas scikit-learn matplotlib seaborn numpy
```

### Usage
```bash
python 2_linear_regression.py
```

### Sample Output
```
Training Metrics:
  MAE: $45,234.50
  RMSE: $67,890.25
  R² Score: 0.8945

Testing Metrics:
  MAE: $51,234.75
  RMSE: $73,456.10
  R² Score: 0.8756

Predicted House Price: $425,675.50
```

---

## Project 3: Matrix Operations Tool

### Description
Interactive tool for performing mathematical operations on matrices using NumPy.

### Features
- ✓ Matrix input from user
- ✓ Operations:
  - Addition
  - Subtraction
  - Multiplication
  - Transpose
  - Determinant
  - Inverse
  - Eigenvalues & Eigenvectors
  - QR Decomposition
  - Singular Value Decomposition (SVD)
  - Scalar Multiplication
- ✓ Interactive menu system
- ✓ Operation history tracking
- ✓ Store multiple matrices
- ✓ Display matrices in formatted output

### Installation
```bash
pip install numpy
```

### Usage
```bash
python 3_matrix_operations_tool.py
```

### Example
```
1. Create/Input Matrix
   Enter matrix name: A
   Number of rows: 2
   Number of columns: 2
   Elements: 1, 2, 3, 4

2. Matrix Operations
   Choose operation: 6 (Transpose)
   Result displayed

3. View History
   Displays all operations performed
```

---

## Requirements (Slab 1)

Create `requirements_slab1.txt`:
```
pandas==1.5.3
matplotlib==3.7.1
seaborn==0.12.2
numpy==1.24.3
scikit-learn==1.3.0
```

Install all at once:
```bash
pip install -r requirements_slab1.txt
```

---

## Getting Started

1. **Navigate to Slab1 directory:**
   ```bash
   cd Slab1_Beginners
   ```

2. **Choose a project:**
   - Data Analysis: `python 1_data_analysis.py`
   - House Price Prediction: `python 2_linear_regression.py`
   - Matrix Operations: `python 3_matrix_operations_tool.py`

3. **Follow on-screen instructions**

---

## Learning Outcomes

### Data Analysis Project
- Understanding data structure and types
- Statistical analysis fundamentals
- Data visualization best practices
- Correlation and relationship analysis

### Linear Regression Project
- Machine learning workflow
- Data preprocessing techniques
- Model training and evaluation
- Performance metrics interpretation
- Predictive modeling

### Matrix Operations Project
- Linear algebra concepts
- NumPy library mastery
- Matrix operations and transformations
- Eigenvalue decomposition
- Advanced mathematical operations

---

## Troubleshooting

### Common Issues

**Import Error: No module named 'pandas'**
```bash
pip install pandas
```

**CSV File Not Found**
- Place your CSV in the same directory as the script
- Or provide absolute path to the file

**Memory Error with Large Datasets**
- Reduce dataset size
- Use data sampling
- Process in chunks

---

## Dataset Sources

- Kaggle: https://www.kaggle.com/datasets
- UCI Machine Learning Repository: https://archive.ics.uci.edu/
- Kaggle House Prices Dataset: https://www.kaggle.com/c/house-prices-advanced-regression-techniques/data

---

## Next Steps

After completing Slab 1, you'll be ready for Slab 2 (Intermediate) projects involving:
- Voice recognition and synthesis
- Web development with Flask/Django
- AI/ML APIs integration
- Advanced NLP tasks

---

## Support

For issues or questions:
1. Check the code comments
2. Review the function docstrings
3. Check error messages for hints
4. Refer to documentation links in the code

