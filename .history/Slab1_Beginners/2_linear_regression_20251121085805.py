"""
Linear Regression Model for House Price Prediction
Predicts house prices based on features like rooms, location, size, etc.
Dataset source: Kaggle (using sample data or specify your own CSV)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import warnings
warnings.filterwarnings('ignore')

def create_sample_dataset():
    """Create a sample house price dataset"""
    np.random.seed(42)
    n_samples = 200
    
    data = {
        'NumRooms': np.random.randint(1, 6, n_samples),
        'Size': np.random.randint(800, 5000, n_samples),
        'Age': np.random.randint(0, 50, n_samples),
        'Location': np.random.choice(['Downtown', 'Suburb', 'Rural', 'Waterfront'], n_samples),
        'Garage': np.random.randint(0, 4, n_samples),
        'YearBuilt': np.random.randint(1970, 2024, n_samples),
    }
    
    df = pd.DataFrame(data)
    
    # Generate house prices based on features (with some randomness)
    base_price = 50000
    df['Price'] = (
        base_price +
        (df['NumRooms'] * 25000) +
        (df['Size'] * 50) +
        (-df['Age'] * 1000) +
        (df['Garage'] * 15000) +
        (df['YearBuilt'] - 1970) * 500
    )
    
    # Add location multiplier
    location_multiplier = {'Downtown': 1.5, 'Suburb': 1.0, 'Rural': 0.8, 'Waterfront': 2.0}
    df['Price'] = df['Price'] * df['Location'].map(location_multiplier)
    
    # Add random noise
    df['Price'] += np.random.normal(0, 20000, n_samples)
    
    return df

def load_data(csv_path=None):
    """Load data from CSV or create sample dataset"""
    if csv_path:
        try:
            df = pd.read_csv(csv_path)
            print(f"✓ Loaded data from {csv_path}")
            return df
        except FileNotFoundError:
            print(f"✗ File not found. Creating sample dataset...")
            return create_sample_dataset()
    else:
        print("Creating sample house price dataset...")
        return create_sample_dataset()

def preprocess_data(df):
    """Preprocess the dataset"""
    print("\n" + "="*60)
    print("DATA PREPROCESSING")
    print("="*60)
    
    # Check for missing values
    print("\nMissing Values:")
    print(df.isnull().sum())
    
    # Handle categorical variables
    df_processed = df.copy()
    
    # Encode categorical variables
    categorical_cols = df_processed.select_dtypes(include=['object']).columns
    label_encoders = {}
    
    for col in categorical_cols:
        le = LabelEncoder()
        df_processed[col] = le.fit_transform(df_processed[col])
        label_encoders[col] = le
        print(f"\n✓ Encoded '{col}':")
        for i, label in enumerate(le.classes_):
            print(f"  {label}: {i}")
    
    # Display processed data info
    print("\n\nProcessed Dataset:")
    print(df_processed.head())
    print(f"\nDataset shape: {df_processed.shape}")
    
    return df_processed, label_encoders

def analyze_correlations(df):
    """Analyze feature correlations"""
    print("\n" + "="*60)
    print("CORRELATION ANALYSIS")
    print("="*60)
    
    # Calculate correlations
    correlation_matrix = df.corr()
    
    print("\nCorrelation with Price:")
    price_correlation = correlation_matrix['Price'].sort_values(ascending=False)
    print(price_correlation)
    
    # Visualize correlations
    plt.figure(figsize=(10, 8))
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, 
                fmt='.2f', square=True, linewidths=1, cbar_kws={"shrink": 0.8})
    plt.title('Feature Correlation Matrix', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('correlation_heatmap.png', dpi=300, bbox_inches='tight')
    print("\n✓ Correlation heatmap saved as 'correlation_heatmap.png'")
    plt.show()

def train_model(df_processed):
    """Train linear regression model"""
    print("\n" + "="*60)
    print("MODEL TRAINING")
    print("="*60)
    
    # Separate features and target
    X = df_processed.drop('Price', axis=1)
    y = df_processed['Price']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print(f"\nTraining set size: {len(X_train)}")
    print(f"Testing set size: {len(X_test)}")
    
    # Standardize features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train model
    model = LinearRegression()
    model.fit(X_train_scaled, y_train)
    
    print("\n✓ Model trained successfully!")
    
    # Display model coefficients
    print("\nModel Coefficients:")
    feature_names = X.columns
    for feature, coef in zip(feature_names, model.coef_):
        print(f"  {feature}: {coef:.2f}")
    print(f"  Intercept: {model.intercept_:.2f}")
    
    return model, scaler, X_train_scaled, X_test_scaled, y_train, y_test, X, y

def evaluate_model(model, X_train_scaled, X_test_scaled, y_train, y_test):
    """Evaluate model performance"""
    print("\n" + "="*60)
    print("MODEL EVALUATION")
    print("="*60)
    
    # Predictions
    y_train_pred = model.predict(X_train_scaled)
    y_test_pred = model.predict(X_test_scaled)
    
    # Metrics
    train_mae = mean_absolute_error(y_train, y_train_pred)
    test_mae = mean_absolute_error(y_test, y_test_pred)
    train_mse = mean_squared_error(y_train, y_train_pred)
    test_mse = mean_squared_error(y_test, y_test_pred)
    train_rmse = np.sqrt(train_mse)
    test_rmse = np.sqrt(test_mse)
    train_r2 = r2_score(y_train, y_train_pred)
    test_r2 = r2_score(y_test, y_test_pred)
    
    print(f"\nTraining Metrics:")
    print(f"  MAE: ${train_mae:,.2f}")
    print(f"  RMSE: ${train_rmse:,.2f}")
    print(f"  R² Score: {train_r2:.4f}")
    
    print(f"\nTesting Metrics:")
    print(f"  MAE: ${test_mae:,.2f}")
    print(f"  RMSE: ${test_rmse:,.2f}")
    print(f"  R² Score: {test_r2:.4f}")
    
    # Visualize predictions
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Training predictions
    axes[0].scatter(y_train, y_train_pred, alpha=0.6, color='blue')
    axes[0].plot([y_train.min(), y_train.max()], [y_train.min(), y_train.max()], 
                 'r--', lw=2)
    axes[0].set_xlabel('Actual Price ($)')
    axes[0].set_ylabel('Predicted Price ($)')
    axes[0].set_title(f'Training Set (R² = {train_r2:.4f})')
    axes[0].grid(True, alpha=0.3)
    
    # Testing predictions
    axes[1].scatter(y_test, y_test_pred, alpha=0.6, color='green')
    axes[1].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 
                 'r--', lw=2)
    axes[1].set_xlabel('Actual Price ($)')
    axes[1].set_ylabel('Predicted Price ($)')
    axes[1].set_title(f'Testing Set (R² = {test_r2:.4f})')
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('model_predictions.png', dpi=300, bbox_inches='tight')
    print("\n✓ Prediction plots saved as 'model_predictions.png'")
    plt.show()

def make_predictions(model, scaler, feature_names, label_encoders):
    """Make predictions on new data"""
    print("\n" + "="*60)
    print("MAKE PREDICTIONS")
    print("="*60)
    
    while True:
        print("\nEnter house details (or 'quit' to exit):")
        try:
            features = {}
            for feature in feature_names:
                if feature in label_encoders:
                    print(f"\nOptions for {feature}:")
                    for i, label in enumerate(label_encoders[feature].classes_):
                        print(f"  {i}: {label}")
                    value = int(input(f"Select {feature} (number): "))
                    features[feature] = value
                else:
                    value = float(input(f"Enter {feature}: "))
                    features[feature] = value
            
            # Prepare input
            X_input = pd.DataFrame([features])
            X_input_scaled = scaler.transform(X_input)
            
            # Predict
            predicted_price = model.predict(X_input_scaled)[0]
            print(f"\n✓ Predicted House Price: ${predicted_price:,.2f}")
            
        except ValueError:
            if 'quit' in str(features).lower():
                break
            print("Invalid input. Please try again.")

def main():
    """Main function"""
    print("╔════════════════════════════════════════════════════════╗")
    print("║   Linear Regression: House Price Prediction            ║")
    print("╚════════════════════════════════════════════════════════╝")
    
    # Load data
    df = load_data()  # or load_data('path_to_kaggle_dataset.csv')
    
    # Preprocess data
    df_processed, label_encoders = preprocess_data(df)
    
    # Analyze correlations
    analyze_correlations(df_processed)
    
    # Train model
    model, scaler, X_train_scaled, X_test_scaled, y_train, y_test, X, y = train_model(df_processed)
    
    # Evaluate model
    evaluate_model(model, X_train_scaled, X_test_scaled, y_train, y_test)
    
    # Make predictions
    make_predictions(model, scaler, X.columns, label_encoders)

if __name__ == "__main__":
    main()
