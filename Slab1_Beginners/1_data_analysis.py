"""
Data Analysis with Pandas and Matplotlib
Loading CSV file, performing basic data analysis tasks, and creating visualizations
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# Create sample dataset (you can replace with your own CSV file)
def create_sample_data():
    """Create sample dataset for demonstration"""
    data = {
        'Product': ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'],
        'Sales': [45000, 52000, 48000, 61000, 55000, 58000, 62000, 59000],
        'Profit': [9000, 12000, 9500, 15000, 11000, 13000, 15500, 14000],
        'Region': ['North', 'South', 'East', 'West', 'North', 'South', 'East', 'West'],
        'Quantity': [150, 200, 160, 220, 180, 190, 210, 200]
    }
    return pd.DataFrame(data)

def load_data(csv_path=None):
    """Load data from CSV file or create sample data"""
    if csv_path:
        try:
            # Validate path to prevent path traversal attacks
            csv_path = os.path.abspath(csv_path)
            if not os.path.exists(csv_path):
                raise FileNotFoundError(f"File not found: {csv_path}")
            if not csv_path.endswith('.csv'):
                raise ValueError("File must be a CSV file (.csv)")
            df = pd.read_csv(csv_path)
            print(f"✓ Successfully loaded data from {csv_path}")
            return df
        except (FileNotFoundError, ValueError, pd.errors.ParserError) as e:
            print(f"✗ Error loading file: {e}. Using sample data instead.")
            return create_sample_data()
        except Exception as e:
            print(f"✗ Unexpected error: {e}. Using sample data instead.")
            return create_sample_data()
    else:
        print("Creating sample dataset...")
        return create_sample_data()

def perform_basic_analysis(df):
    """Perform basic data analysis tasks"""
    print("\n" + "="*60)
    print("BASIC DATA ANALYSIS")
    print("="*60)
    
    # Display first few rows
    print("\nFirst few rows of the dataset:")
    print(df.head())
    
    # Dataset info
    print("\nDataset Information:")
    print(df.info())
    
    # Statistical summary
    print("\nStatistical Summary:")
    print(df.describe())
    
    # Check for missing values
    print("\nMissing Values:")
    print(df.isnull().sum())
    
    # Calculate averages for numeric columns
    print("\nColumn Averages:")
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        avg = df[col].mean()
        median = df[col].median()
        std = df[col].std()
        print(f"  {col}:")
        print(f"    - Average: {avg:.2f}")
        print(f"    - Median: {median:.2f}")
        print(f"    - Std Dev: {std:.2f}")
    
    # Group by analysis
    if 'Region' in df.columns:
        print("\nAverage Sales by Region:")
        region_avg = df.groupby('Region')['Sales'].mean()
        print(region_avg)

def create_visualizations(df):
    """Create various visualizations"""
    print("\n" + "="*60)
    print("CREATING VISUALIZATIONS")
    print("="*60)
    
    # Set style
    sns.set_style("whitegrid")
    plt.rcParams['figure.figsize'] = (15, 10)
    
    # Create subplots
    fig = plt.figure()
    
    # 1. Bar Chart
    ax1 = plt.subplot(2, 3, 1)
    if 'Product' in df.columns and 'Sales' in df.columns:
        df.plot(x='Product', y='Sales', kind='bar', ax=ax1, color='steelblue', legend=False)
        ax1.set_title('Sales by Product', fontsize=12, fontweight='bold')
        ax1.set_xlabel('Product')
        ax1.set_ylabel('Sales ($)')
        plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45)
    
    # 2. Scatter Plot
    ax2 = plt.subplot(2, 3, 2)
    if 'Sales' in df.columns and 'Profit' in df.columns:
        ax2.scatter(df['Sales'], df['Profit'], s=100, alpha=0.6, color='coral')
        ax2.set_title('Sales vs Profit', fontsize=12, fontweight='bold')
        ax2.set_xlabel('Sales ($)')
        ax2.set_ylabel('Profit ($)')
        
        # Add trend line
        z = np.polyfit(df['Sales'], df['Profit'], 1)
        p = np.poly1d(z)
        ax2.plot(df['Sales'], p(df['Sales']), "r--", alpha=0.8, linewidth=2)
    
    # 3. Line Chart
    ax3 = plt.subplot(2, 3, 3)
    if 'Product' in df.columns and 'Quantity' in df.columns:
        df.plot(x='Product', y='Quantity', kind='line', ax=ax3, marker='o', 
                color='green', linewidth=2, markersize=8, legend=False)
        ax3.set_title('Quantity Trend', fontsize=12, fontweight='bold')
        ax3.set_xlabel('Product')
        ax3.set_ylabel('Quantity')
        plt.setp(ax3.xaxis.get_majorticklabels(), rotation=45)
    
    # 4. Box Plot
    ax4 = plt.subplot(2, 3, 4)
    if 'Sales' in df.columns:
        df['Sales'].plot(kind='box', ax=ax4, color='purple')
        ax4.set_title('Sales Distribution', fontsize=12, fontweight='bold')
        ax4.set_ylabel('Sales ($)')
    
    # 5. Pie Chart
    ax5 = plt.subplot(2, 3, 5)
    if 'Product' in df.columns and 'Sales' in df.columns:
        df.set_index('Product')['Sales'].plot(kind='pie', ax=ax5, autopct='%1.1f%%')
        ax5.set_title('Sales Distribution by Product', fontsize=12, fontweight='bold')
        ax5.set_ylabel('')
    
    # 6. Heatmap (correlation)
    ax6 = plt.subplot(2, 3, 6)
    numeric_df = df.select_dtypes(include=[np.number])
    if len(numeric_df.columns) > 1:
        correlation_matrix = numeric_df.corr()
        sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
                    ax=ax6, cbar_kws={'label': 'Correlation'})
        ax6.set_title('Correlation Heatmap', fontsize=12, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('data_analysis_visualizations.png', dpi=300, bbox_inches='tight')
    print("✓ Visualizations saved as 'data_analysis_visualizations.png'")
    plt.show()

def provide_insights(df):
    """Provide insights and observations"""
    print("\n" + "="*60)
    print("INSIGHTS AND OBSERVATIONS")
    print("="*60)
    
    numeric_df = df.select_dtypes(include=[np.number])
    
    # Find max and min values
    if 'Sales' in df.columns:
        max_sales_idx = df['Sales'].idxmax()
        min_sales_idx = df['Sales'].idxmin()
        print(f"\n• Highest Sales: {df.loc[max_sales_idx, 'Sales']:.2f}")
        if 'Product' in df.columns:
            print(f"  Product: {df.loc[max_sales_idx, 'Product']}")
        
        print(f"\n• Lowest Sales: {df.loc[min_sales_idx, 'Sales']:.2f}")
        if 'Product' in df.columns:
            print(f"  Product: {df.loc[min_sales_idx, 'Product']}")
    
    # Regional insights
    if 'Region' in df.columns and 'Sales' in df.columns:
        print(f"\n• Regional Performance:")
        regional_sales = df.groupby('Region')['Sales'].agg(['sum', 'mean', 'count'])
        print(regional_sales)
    
    # Correlation insights
    if len(numeric_df.columns) > 1:
        print(f"\n• Correlation Analysis:")
        corr_matrix = numeric_df.corr()
        for i in range(len(corr_matrix.columns)):
            for j in range(i+1, len(corr_matrix.columns)):
                col1 = corr_matrix.columns[i]
                col2 = corr_matrix.columns[j]
                corr_val = corr_matrix.iloc[i, j]
                if abs(corr_val) > 0.5:
                    relationship = "Strong" if abs(corr_val) > 0.7 else "Moderate"
                    direction = "positive" if corr_val > 0 else "negative"
                    print(f"  {relationship} {direction} correlation between {col1} and {col2}: {corr_val:.3f}")

def main():
    """Main function"""
    print("╔════════════════════════════════════════════════════════╗")
    print("║  Data Analysis with Pandas and Matplotlib              ║")
    print("╚════════════════════════════════════════════════════════╝")
    
    # Load data
    # Replace 'your_file.csv' with your actual CSV file path
    df = load_data()  # or load_data('path_to_your_file.csv')
    
    # Perform analysis
    perform_basic_analysis(df)
    
    # Create visualizations
    create_visualizations(df)
    
    # Provide insights
    provide_insights(df)

if __name__ == "__main__":
    main()
