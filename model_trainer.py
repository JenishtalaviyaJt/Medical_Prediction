import pandas as pd
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import os

def train_model():
    """
    Train a machine learning model for disease prediction based on symptoms.
    """
    # Check if dataset exists, if not generate it
    if not os.path.exists("disease_dataset.csv"):
        print("Dataset not found. Generating new dataset...")
        from dataset_generator import save_dataset
        df = save_dataset()
    else:
        print("Loading existing dataset...")
        df = pd.read_csv("disease_dataset.csv")
    
    print(f"Dataset loaded with {len(df)} records")
    
    # Prepare data
    X = df.drop("disease", axis=1)
    y = df["disease"]
    
    # Load or create disease encoder
    if os.path.exists("disease_encoder.pkl"):
        disease_encoder = joblib.load("disease_encoder.pkl")
        y_encoded = disease_encoder.transform(y)
    else:
        from sklearn.preprocessing import LabelEncoder
        disease_encoder = LabelEncoder()
        y_encoded = disease_encoder.fit_transform(y)
        joblib.dump(disease_encoder, "disease_encoder.pkl")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)
    print(f"Training set: {X_train.shape[0]} samples, Test set: {X_test.shape[0]} samples")
    
    # Train model
    print("Training Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate model
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Model accuracy: {accuracy:.4f}")
    
    # Print detailed evaluation
    print("\nClassification Report:")
    class_names = disease_encoder.classes_
    print(classification_report(y_test, y_pred, target_names=class_names))
    
    # Save model
    joblib.dump(model, "disease_prediction_model.pkl")
    print("Model saved as 'disease_prediction_model.pkl'")
    
    return model, disease_encoder

def predict_disease(symptoms, model=None, disease_encoder=None, symptoms_list=None):
    """
    Predict disease based on symptoms.
    
    Args:
        symptoms (list): List of symptoms
        model: Trained model (will load if None)
        disease_encoder: Disease label encoder (will load if None)
        symptoms_list: List of all possible symptoms (will load if None)
        
    Returns:
        dict: Prediction results with disease names and probabilities
    """
    # Load model if not provided
    if model is None:
        if os.path.exists("disease_prediction_model.pkl"):
            model = joblib.load("disease_prediction_model.pkl")
        else:
            raise FileNotFoundError("Model not found. Please train the model first.")
    
    # Load disease encoder if not provided
    if disease_encoder is None:
        if os.path.exists("disease_encoder.pkl"):
            disease_encoder = joblib.load("disease_encoder.pkl")
        else:
            raise FileNotFoundError("Disease encoder not found. Please train the model first.")
    
    # Load symptoms list if not provided
    if symptoms_list is None:
        if os.path.exists("symptoms_list.pkl"):
            symptoms_list = joblib.load("symptoms_list.pkl")
        else:
            raise FileNotFoundError("Symptoms list not found. Please generate the dataset first.")
    
    # Prepare input data
    input_data = {symptom: 0 for symptom in symptoms_list}
    for symptom in symptoms:
        if symptom in input_data:
            input_data[symptom] = 1
    
    input_df = pd.DataFrame([input_data])
    
    # Make prediction
    prediction_encoded = model.predict(input_df)
    prediction_proba = model.predict_proba(input_df)
    
    # Get top 3 predictions
    top_indices = prediction_proba[0].argsort()[-3:][::-1]
    top_diseases = [disease_encoder.inverse_transform([idx])[0] for idx in top_indices]
    top_probabilities = [prediction_proba[0][idx] * 100 for idx in top_indices]
    
    # Format results
    results = {
        "top_diseases": [
            {"disease": disease, "probability": prob} 
            for disease, prob in zip(top_diseases, top_probabilities)
        ],
        "primary_prediction": top_diseases[0]
    }
    
    return results

if __name__ == "__main__":
    model, encoder = train_model()
    
    # Test prediction with sample symptoms
    test_symptoms = ["fever", "cough", "fatigue", "sore throat"]
    symptoms_list = joblib.load("symptoms_list.pkl")
    
    print("\nTesting prediction with sample symptoms:", test_symptoms)
    prediction = predict_disease(test_symptoms, model, encoder, symptoms_list)
    
    print("\nPrediction Results:")
    for i, result in enumerate(prediction["top_diseases"]):
        print(f"{i+1}. {result['disease']} - {result['probability']:.1f}% probability")
    
    print(f"\nPrimary prediction: {prediction['primary_prediction']}")
    
    # Load treatment recommendations
    treatments = joblib.load("disease_treatments.pkl")
    primary_disease = prediction["primary_prediction"]
    
    if primary_disease in treatments:
        treatment = treatments[primary_disease]
        print("\nRecommended Treatment:")
        print("Medicines:")
        for med in treatment["medicines"]:
            print(f"• {med}")
        print("\nAdvice:")
        print(treatment["advice"])