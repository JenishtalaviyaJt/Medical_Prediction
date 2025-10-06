import joblib
import os
import pandas as pd
from model_trainer import predict_disease

class TreatmentRecommender:
    """
    A class to recommend treatments based on predicted diseases.
    """
    def __init__(self):
        """
        Initialize the treatment recommender by loading necessary data.
        """
        # Load treatment data
        if os.path.exists("disease_treatments.pkl"):
            self.treatments = joblib.load("disease_treatments.pkl")
        else:
            raise FileNotFoundError("Treatment data not found. Please generate the dataset first.")
        
        # Load model and encoders if needed for prediction
        if os.path.exists("disease_prediction_model.pkl"):
            self.model = joblib.load("disease_prediction_model.pkl")
        else:
            self.model = None
            
        if os.path.exists("disease_encoder.pkl"):
            self.disease_encoder = joblib.load("disease_encoder.pkl")
        else:
            self.disease_encoder = None
            
        if os.path.exists("symptoms_list.pkl"):
            self.symptoms_list = joblib.load("symptoms_list.pkl")
        else:
            self.symptoms_list = None
    
    def get_treatment(self, disease):
        """
        Get treatment recommendations for a specific disease.
        
        Args:
            disease (str): The disease name
            
        Returns:
            dict: Treatment recommendations including medicines and advice
        """
        if disease in self.treatments:
            return self.treatments[disease]
        else:
            return {
                "medicines": ["Consult a healthcare professional for appropriate medication"],
                "advice": "This condition requires professional medical evaluation. Please consult a healthcare provider."
            }
    
    def recommend_from_symptoms(self, symptoms):
        """
        Recommend treatment based on symptoms.
        
        Args:
            symptoms (list): List of symptoms
            
        Returns:
            dict: Prediction and treatment recommendations
        """
        # Predict disease
        prediction = predict_disease(
            symptoms, 
            model=self.model, 
            disease_encoder=self.disease_encoder, 
            symptoms_list=self.symptoms_list
        )
        
        # Get primary disease
        primary_disease = prediction["primary_prediction"]
        
        # Get treatment for primary disease
        treatment = self.get_treatment(primary_disease)
        
        # Combine prediction and treatment
        result = {
            "prediction": prediction,
            "treatment": treatment
        }
        
        return result
    
    def get_all_treatments(self):
        """
        Get all available treatments in the system.
        
        Returns:
            dict: All disease treatments
        """
        return self.treatments
    
    def add_custom_treatment(self, disease, medicines, advice):
        """
        Add or update a custom treatment for a disease.
        
        Args:
            disease (str): Disease name
            medicines (list): List of recommended medicines
            advice (str): Treatment advice
        """
        self.treatments[disease] = {
            "medicines": medicines,
            "advice": advice
        }
        
        # Save updated treatments
        joblib.dump(self.treatments, "disease_treatments.pkl")
        print(f"Custom treatment for {disease} added successfully")

def main():
    """
    Test the treatment recommender.
    """
    try:
        recommender = TreatmentRecommender()
        
        # Test with sample symptoms
        test_symptoms = ["fever", "cough", "fatigue", "sore throat"]
        print(f"Testing treatment recommendation for symptoms: {test_symptoms}")
        
        result = recommender.recommend_from_symptoms(test_symptoms)
        
        print("\nPrediction Results:")
        for i, disease_info in enumerate(result["prediction"]["top_diseases"]):
            print(f"{i+1}. {disease_info['disease']} - {disease_info['probability']:.1f}% probability")
        
        print("\nRecommended Treatment:")
        print("Medicines:")
        for med in result["treatment"]["medicines"]:
            print(f"• {med}")
        
        print("\nAdvice:")
        print(result["treatment"]["advice"])
        
    except Exception as e:
        print(f"Error: {e}")
        print("Please make sure to run dataset_generator.py and model_trainer.py first.")

if __name__ == "__main__":
    main()