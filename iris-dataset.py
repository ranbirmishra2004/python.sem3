"""
Q20: Load Iris dataset, train Logistic Regression model, and report accuracy
Requires: pip install scikit-learn numpy pandas matplotlib
"""

import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, classification_report, 
                            confusion_matrix, precision_score, 
                            recall_score, f1_score)
import warnings
warnings.filterwarnings('ignore')


def load_and_explore_dataset():
    """Load the Iris dataset and display basic information"""
    print("="*70)
    print("Loading Iris Dataset")
    print("="*70)
    
    # Load iris dataset
    iris = load_iris()
    
    # Create DataFrame for better visualization
    df = pd.DataFrame(
        data=iris.data,
        columns=iris.feature_names
    )
    df['target'] = iris.target
    df['species'] = df['target'].map({0: 'setosa', 1: 'versicolor', 2: 'virginica'})
    
    print("\nDataset Information:")
    print(f"Number of samples: {len(df)}")
    print(f"Number of features: {len(iris.feature_names)}")
    print(f"Target classes: {iris.target_names}")
    
    print("\nFirst 5 rows of the dataset:")
    print(df.head())
    
    print("\nDataset Statistics:")
    print(df.describe())
    
    print("\nClass Distribution:")
    print(df['species'].value_counts())
    
    return iris, df


def split_dataset(X, y, test_size=0.3, random_state=42):
    """Split dataset into training and testing sets"""
    print("\n" + "="*70)
    print("Splitting Dataset")
    print("="*70)
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, 
        test_size=test_size, 
        random_state=random_state,
        stratify=y  # Maintain class distribution
    )
    
    print(f"\nTraining set size: {len(X_train)} samples")
    print(f"Testing set size: {len(X_test)} samples")
    print(f"Test size ratio: {test_size*100}%")
    
    print("\nTraining set class distribution:")
    unique, counts = np.unique(y_train, return_counts=True)
    for cls, count in zip(unique, counts):
        print(f"  Class {cls}: {count} samples")
    
    print("\nTesting set class distribution:")
    unique, counts = np.unique(y_test, return_counts=True)
    for cls, count in zip(unique, counts):
        print(f"  Class {cls}: {count} samples")
    
    return X_train, X_test, y_train, y_test


def train_model(X_train, y_train):
    """Train Logistic Regression model"""
    print("\n" + "="*70)
    print("Training Logistic Regression Model")
    print("="*70)
    
    # Create and train the model
    model = LogisticRegression(
        max_iter=200,
        random_state=42,
        solver='lbfgs',
        multi_class='multinomial'
    )
    
    print("\nModel Parameters:")
    print(f"  Solver: {model.solver}")
    print(f"  Max iterations: {model.max_iter}")
    print(f"  Multi-class strategy: {model.multi_class}")
    
    print("\nTraining the model...")
    model.fit(X_train, y_train)
    print("Training completed!")
    
    return model


def evaluate_model(model, X_train, X_test, y_train, y_test, target_names):
    """Evaluate the model and display metrics"""
    print("\n" + "="*70)
    print("Model Evaluation")
    print("="*70)
    
    # Make predictions
    y_train_pred = model.predict(X_train)
    y_test_pred = model.predict(X_test)
    
    # Calculate accuracy
    train_accuracy = accuracy_score(y_train, y_train_pred)
    test_accuracy = accuracy_score(y_test, y_test_pred)
    
    print("\n" + "-"*70)
    print("ACCURACY SCORES")
    print("-"*70)
    print(f"Training Accuracy: {train_accuracy:.4f} ({train_accuracy*100:.2f}%)")
    print(f"Testing Accuracy:  {test_accuracy:.4f} ({test_accuracy*100:.2f}%)")
    print("-"*70)
    
    # Additional metrics
    precision = precision_score(y_test, y_test_pred, average='weighted')
    recall = recall_score(y_test, y_test_pred, average='weighted')
    f1 = f1_score(y_test, y_test_pred, average='weighted')
    
    print("\nAdditional Metrics (Weighted Average):")
    print(f"  Precision: {precision:.4f}")
    print(f"  Recall:    {recall:.4f}")
    print(f"  F1-Score:  {f1:.4f}")
    
    # Confusion Matrix
    print("\nConfusion Matrix:")
    cm = confusion_matrix(y_test, y_test_pred)
    print(cm)
    
    # Classification Report
    print("\nDetailed Classification Report:")
    print(classification_report(y_test, y_test_pred, target_names=target_names))
    
    return test_accuracy


def predict_samples(model, X_test, y_test, target_names, num_samples=5):
    """Show predictions for sample data points"""
    print("\n" + "="*70)
    print(f"Sample Predictions (First {num_samples} test samples)")
    print("="*70)
    
    # Get predictions and probabilities
    predictions = model.predict(X_test[:num_samples])
    probabilities = model.predict_proba(X_test[:num_samples])
    
    print(f"\n{'Sample':<8} {'True Label':<15} {'Predicted':<15} {'Confidence':<12}")
    print("-"*70)
    
    for i in range(min(num_samples, len(X_test))):
        true_label = target_names[y_test[i]]
        pred_label = target_names[predictions[i]]
        confidence = np.max(probabilities[i]) * 100
        
        match_symbol = "✓" if y_test[i] == predictions[i] else "✗"
        print(f"{i+1:<8} {true_label:<15} {pred_label:<15} {confidence:>6.2f}%  {match_symbol}")
    
    print("-"*70)


def interactive_prediction(model, feature_names, target_names):
    """Allow user to input custom values for prediction"""
    print("\n" + "="*70)
    print("Interactive Prediction")
    print("="*70)
    
    print("\nEnter feature values for prediction:")
    
    try:
        features = []
        for feature_name in feature_names:
            value = float(input(f"  {feature_name}: "))
            features.append(value)
        
        # Make prediction
        X_input = np.array([features])
        prediction = model.predict(X_input)[0]
        probabilities = model.predict_proba(X_input)[0]
        
        print("\n" + "-"*70)
        print("Prediction Results:")
        print("-"*70)
        print(f"Predicted Class: {target_names[prediction]}")
        print(f"Confidence: {np.max(probabilities)*100:.2f}%")
        
        print("\nClass Probabilities:")
        for i, (target, prob) in enumerate(zip(target_names, probabilities)):
            print(f"  {target:<12}: {prob*100:>6.2f}%")
        print("-"*70)
        
    except ValueError:
        print("Invalid input! Please enter numeric values.")
    except Exception as e:
        print(f"An error occurred: {e}")


def main():
    print("="*70)
    print("IRIS DATASET - LOGISTIC REGRESSION CLASSIFIER")
    print("="*70)
    
    # Load and explore dataset
    iris, df = load_and_explore_dataset()
    
    # Prepare features and target
    X = iris.data
    y = iris.target
    
    # Split dataset
    X_train, X_test, y_train, y_test = split_dataset(X, y, test_size=0.3)
    
    # Train model
    model = train_model(X_train, y_train)
    
    # Evaluate model
    test_accuracy = evaluate_model(
        model, X_train, X_test, y_train, y_test, iris.target_names
    )
    
    # Show sample predictions
    predict_samples(model, X_test, y_test, iris.target_names, num_samples=10)
    
    # Interactive mode
    while True:
        print("\n" + "="*70)
        print("Options:")
        print("1. Make custom prediction")
        print("2. Show more sample predictions")
        print("3. Exit")
        
        try:
            choice = int(input("\nEnter your choice (1-3): "))
            
            if choice == 1:
                interactive_prediction(model, iris.feature_names, iris.target_names)
            elif choice == 2:
                num_samples = int(input("How many samples to show? "))
                predict_samples(model, X_test, y_test, iris.target_names, num_samples)
            elif choice == 3:
                print("\nExiting program. Goodbye!")
                break
            else:
                print("Invalid choice! Please enter 1, 2, or 3.")
        
        except ValueError:
            print("Invalid input! Please enter a number.")
        except KeyboardInterrupt:
            print("\n\nProgram interrupted by user.")
            break


if __name__ == "__main__":
    main()