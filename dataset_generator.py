import pandas as pd
import numpy as np
import joblib
from sklearn.preprocessing import LabelEncoder

def generate_disease_dataset():
    """
    Generate a synthetic dataset for disease prediction based on symptoms.
    Returns the dataset and treatment recommendations dictionary.
    """
    # Define list of all possible symptoms
    symptoms_list = [
        "fever", "cough", "fatigue", "difficulty breathing", "headache",
        "sore throat", "body aches", "runny nose", "nausea", "vomiting",
        "diarrhea", "chills", "loss of taste", "loss of smell", "rash",
        "joint pain", "chest pain", "abdominal pain", "dizziness", "confusion",
        "back pain", "swollen lymph nodes", "sweating", "weight loss", "anxiety",
        "insomnia", "blurred vision", "ear pain", "numbness", "tingling",
        "swelling", "itching", "dry mouth", "excessive thirst", "frequent urination",
        "blood in urine", "blood in stool", "constipation", "heartburn", "loss of appetite"
    ]
    
    # Define diseases and their common symptoms
    disease_symptoms = {
        "Common Cold": ["fever", "cough", "runny nose", "sore throat", "fatigue"],
        "Flu": ["fever", "cough", "fatigue", "body aches", "headache", "chills"],
        "COVID-19": ["fever", "cough", "difficulty breathing", "fatigue", "loss of taste", "loss of smell"],
        "Pneumonia": ["fever", "cough", "difficulty breathing", "chest pain", "fatigue"],
        "Bronchitis": ["cough", "chest pain", "fatigue", "difficulty breathing", "fever"],
        "Asthma": ["difficulty breathing", "chest pain", "cough", "wheezing"],
        "Allergies": ["runny nose", "itching", "rash", "sneezing", "watery eyes"],
        "Migraine": ["headache", "nausea", "sensitivity to light", "blurred vision"],
        "Food Poisoning": ["nausea", "vomiting", "diarrhea", "abdominal pain", "fever"],
        "Gastroenteritis": ["diarrhea", "nausea", "vomiting", "abdominal pain", "fever"],
        "Urinary Tract Infection": ["frequent urination", "burning sensation", "blood in urine", "abdominal pain"],
        "Diabetes": ["excessive thirst", "frequent urination", "fatigue", "weight loss", "blurred vision"],
        "Hypertension": ["headache", "chest pain", "dizziness", "shortness of breath"],
        "Anemia": ["fatigue", "weakness", "pale skin", "dizziness", "shortness of breath"],
        "Thyroid Disorder": ["fatigue", "weight changes", "cold sensitivity", "dry skin", "depression"]
    }
    
    # Create treatment recommendations
    disease_treatments = {
        "Common Cold": {
            "medicines": ["Acetaminophen", "Decongestants", "Cough suppressants"],
            "advice": "Rest, stay hydrated, and use saline nasal drops. Symptoms typically resolve within 7-10 days."
        },
        "Flu": {
            "medicines": ["Oseltamivir (Tamiflu)", "Acetaminophen", "Ibuprofen"],
            "advice": "Rest, stay hydrated, and avoid contact with others. Antiviral medications are most effective when started within 48 hours of symptoms."
        },
        "COVID-19": {
            "medicines": ["Acetaminophen", "Ibuprofen", "Antiviral medications (if prescribed)"],
            "advice": "Isolate, monitor symptoms, and seek medical attention if breathing becomes difficult. Follow local health guidelines."
        },
        "Pneumonia": {
            "medicines": ["Antibiotics", "Cough medicine", "Pain relievers"],
            "advice": "Complete the full course of antibiotics, get plenty of rest, and stay hydrated. Follow up with your doctor."
        },
        "Bronchitis": {
            "medicines": ["Cough suppressants", "Bronchodilators", "Antibiotics (if bacterial)"],
            "advice": "Use a humidifier, avoid irritants like smoke, and drink plenty of fluids."
        },
        "Asthma": {
            "medicines": ["Inhaled corticosteroids", "Bronchodilators", "Leukotriene modifiers"],
            "advice": "Identify and avoid triggers, follow your asthma action plan, and use medications as prescribed."
        },
        "Allergies": {
            "medicines": ["Antihistamines", "Decongestants", "Nasal corticosteroids"],
            "advice": "Avoid allergens, keep windows closed during high pollen seasons, and use air purifiers."
        },
        "Migraine": {
            "medicines": ["Triptans", "NSAIDs", "Anti-nausea medications"],
            "advice": "Rest in a dark, quiet room, apply cold compresses, and identify and avoid triggers."
        },
        "Food Poisoning": {
            "medicines": ["Bismuth subsalicylate", "Loperamide", "Oral rehydration solutions"],
            "advice": "Stay hydrated, eat bland foods when you can tolerate them, and rest."
        },
        "Gastroenteritis": {
            "medicines": ["Oral rehydration solutions", "Probiotics", "Anti-diarrheal medications"],
            "advice": "Stay hydrated, eat small, frequent meals of bland foods, and wash hands frequently."
        },
        "Urinary Tract Infection": {
            "medicines": ["Antibiotics", "Pain relievers", "Urinary analgesics"],
            "advice": "Complete the full course of antibiotics, drink plenty of water, and urinate frequently."
        },
        "Diabetes": {
            "medicines": ["Insulin", "Metformin", "Other oral diabetes medications"],
            "advice": "Monitor blood sugar regularly, follow a balanced diet, exercise regularly, and take medications as prescribed."
        },
        "Hypertension": {
            "medicines": ["ACE inhibitors", "Diuretics", "Beta-blockers"],
            "advice": "Reduce sodium intake, exercise regularly, maintain a healthy weight, and manage stress."
        },
        "Anemia": {
            "medicines": ["Iron supplements", "Vitamin B12", "Folic acid"],
            "advice": "Eat iron-rich foods, take supplements as prescribed, and address the underlying cause."
        },
        "Thyroid Disorder": {
            "medicines": ["Levothyroxine", "Methimazole", "Propylthiouracil"],
            "advice": "Take medications consistently, have regular blood tests, and follow up with an endocrinologist."
        }
    }
    
    # Generate synthetic dataset
    data = []
    for disease, symptoms in disease_symptoms.items():
        # Create multiple entries for each disease with different symptom combinations
        for _ in range(50):  # 50 samples per disease
            sample = {symptom: 0 for symptom in symptoms_list}
            # Assign core symptoms with high probability
            for symptom in symptoms:
                if symptom in sample and np.random.random() < 0.9:  # 90% chance of having core symptoms
                    sample[symptom] = 1
            
            # Add some random symptoms
            for symptom in symptoms_list:
                if symptom not in symptoms and np.random.random() < 0.1:  # 10% chance of having non-core symptoms
                    sample[symptom] = 1
            
            sample["disease"] = disease
            data.append(sample)
    
    # Convert to DataFrame
    df = pd.DataFrame(data)
    
    return df, disease_treatments, symptoms_list

def save_dataset():
    """
    Generate and save the dataset and related files.
    """
    print("Generating disease prediction dataset...")
    df, disease_treatments, symptoms_list = generate_disease_dataset()
    
    # Save the dataset
    df.to_csv("disease_dataset.csv", index=False)
    print(f"Dataset saved with {len(df)} records and {len(df.columns)} columns")
    
    # Save the treatment recommendations
    joblib.dump(disease_treatments, "disease_treatments.pkl")
    print("Treatment recommendations saved")
    
    # Save the symptoms list
    joblib.dump(symptoms_list, "symptoms_list.pkl")
    print("Symptoms list saved")
    
    # Create and save disease encoder
    disease_encoder = LabelEncoder()
    disease_encoder.fit(df["disease"])
    joblib.dump(disease_encoder, "disease_encoder.pkl")
    print("Disease encoder saved")
    
    print("Dataset generation complete!")
    return df

if __name__ == "__main__":
    save_dataset()