import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import os
import pickle
import random
import math

class MedicalDiagnosisSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Medical Diagnosis and Treatment System")
        self.root.geometry("900x700")
        self.root.configure(bg="#f0f0f0")
        
        self.symptoms_list = []
        self.selected_symptoms = []
        self.disease_symptoms = {}
        self.disease_treatments = {}
        
        self.setup_ui()
        self.load_or_create_data()
        
    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#2c3e50")
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(header_frame, text="Medical Diagnosis System", 
                              font=("Arial", 24, "bold"), bg="#2c3e50", fg="white")
        title_label.pack(pady=20)
        
        # Main content
        content_frame = tk.Frame(self.root, bg="#f0f0f0")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Symptoms selection
        symptoms_frame = tk.LabelFrame(content_frame, text="Select Symptoms", 
                                      font=("Arial", 12), bg="#f0f0f0")
        symptoms_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Search bar
        search_frame = tk.Frame(symptoms_frame, bg="#f0f0f0")
        search_frame.pack(fill=tk.X, padx=10, pady=10)
        
        search_label = tk.Label(search_frame, text="Search Symptoms:", 
                               font=("Arial", 10), bg="#f0f0f0")
        search_label.pack(side=tk.LEFT, padx=5)
        
        self.search_var = tk.StringVar()
        self.search_var.trace("w", self.update_symptoms_list)
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, 
                               font=("Arial", 10), width=30)
        search_entry.pack(side=tk.LEFT, padx=5)
        
        # Symptoms selection area
        selection_frame = tk.Frame(symptoms_frame, bg="#f0f0f0")
        selection_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Available symptoms
        available_frame = tk.Frame(selection_frame, bg="#f0f0f0")
        available_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        available_label = tk.Label(available_frame, text="Available Symptoms", 
                                  font=("Arial", 10, "bold"), bg="#f0f0f0")
        available_label.pack(pady=5)
        
        self.available_listbox = tk.Listbox(available_frame, selectmode=tk.MULTIPLE, 
                                          font=("Arial", 10), height=15)
        self.available_listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        available_scrollbar = tk.Scrollbar(self.available_listbox)
        available_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.available_listbox.config(yscrollcommand=available_scrollbar.set)
        available_scrollbar.config(command=self.available_listbox.yview)
        
        # Buttons frame
        buttons_frame = tk.Frame(selection_frame, bg="#f0f0f0")
        buttons_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10)
        
        add_button = tk.Button(buttons_frame, text="Add >", command=self.add_symptom,
                              font=("Arial", 10), bg="#3498db", fg="white", width=8)
        add_button.pack(pady=10)
        
        remove_button = tk.Button(buttons_frame, text="< Remove", command=self.remove_symptom,
                                 font=("Arial", 10), bg="#e74c3c", fg="white", width=8)
        remove_button.pack(pady=10)
        
        # Selected symptoms
        selected_frame = tk.Frame(selection_frame, bg="#f0f0f0")
        selected_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        selected_label = tk.Label(selected_frame, text="Selected Symptoms", 
                                 font=("Arial", 10, "bold"), bg="#f0f0f0")
        selected_label.pack(pady=5)
        
        self.selected_listbox = tk.Listbox(selected_frame, selectmode=tk.MULTIPLE, 
                                         font=("Arial", 10), height=15)
        self.selected_listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        selected_scrollbar = tk.Scrollbar(self.selected_listbox)
        selected_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.selected_listbox.config(yscrollcommand=selected_scrollbar.set)
        selected_scrollbar.config(command=self.selected_listbox.yview)
        
        # Diagnosis button
        diagnose_button = tk.Button(content_frame, text="Diagnose", command=self.diagnose,
                                   font=("Arial", 12, "bold"), bg="#2ecc71", fg="white", 
                                   height=2, width=20)
        diagnose_button.pack(pady=20)
        
        # Results area
        results_frame = tk.LabelFrame(content_frame, text="Diagnosis Results", 
                                     font=("Arial", 12), bg="#f0f0f0")
        results_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.result_text = scrolledtext.ScrolledText(results_frame, wrap=tk.WORD, 
                                                   font=("Arial", 11), height=10)
        self.result_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.result_text.config(state=tk.DISABLED)
        
    def load_or_create_data(self):
        """Load or create the disease and symptom data"""
        # Define symptoms list
        self.symptoms_list = [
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
        self.disease_symptoms = {
            "Common Cold": ["fever", "cough", "runny nose", "sore throat", "fatigue"],
            "Flu": ["fever", "cough", "fatigue", "body aches", "headache", "chills"],
            "COVID-19": ["fever", "cough", "difficulty breathing", "fatigue", "loss of taste", "loss of smell"],
            "Pneumonia": ["fever", "cough", "difficulty breathing", "chest pain", "fatigue"],
            "Bronchitis": ["cough", "chest pain", "fatigue", "difficulty breathing", "fever"],
            "Asthma": ["difficulty breathing", "chest pain", "cough"],
            "Allergies": ["runny nose", "itching", "rash", "sneezing"],
            "Migraine": ["headache", "nausea", "blurred vision"],
            "Food Poisoning": ["nausea", "vomiting", "diarrhea", "abdominal pain", "fever"],
            "Gastroenteritis": ["diarrhea", "nausea", "vomiting", "abdominal pain", "fever"],
            "Urinary Tract Infection": ["frequent urination", "blood in urine", "abdominal pain"],
            "Diabetes": ["excessive thirst", "frequent urination", "fatigue", "weight loss", "blurred vision"],
            "Hypertension": ["headache", "chest pain", "dizziness"],
            "Anemia": ["fatigue", "dizziness"],
            "Thyroid Disorder": ["fatigue", "weight loss", "anxiety", "insomnia"]
        }
        
        # Create treatment recommendations
        self.disease_treatments = {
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
        
        # Update the symptoms list in the UI
        self.update_symptoms_list()
                
    def update_symptoms_list(self, *args):
        search_term = self.search_var.get().lower()
        self.available_listbox.delete(0, tk.END)
        
        for symptom in self.symptoms_list:
            if search_term in symptom.lower() and symptom not in self.selected_symptoms:
                self.available_listbox.insert(tk.END, symptom)
                
    def add_symptom(self):
        selected_indices = self.available_listbox.curselection()
        for i in reversed(selected_indices):
            symptom = self.available_listbox.get(i)
            if symptom not in self.selected_symptoms:
                self.selected_symptoms.append(symptom)
                self.selected_listbox.insert(tk.END, symptom)
        self.update_symptoms_list()
        
    def remove_symptom(self):
        selected_indices = self.selected_listbox.curselection()
        for i in reversed(selected_indices):
            symptom = self.selected_listbox.get(i)
            self.selected_symptoms.remove(symptom)
            self.selected_listbox.delete(i)
        self.update_symptoms_list()
    
    def calculate_disease_probability(self, symptoms):
        """
        Calculate the probability of each disease based on the symptoms.
        Uses a simple matching algorithm instead of ML.
        """
        results = {}
        
        for disease, disease_symptoms in self.disease_symptoms.items():
            # Count matching symptoms
            matching_symptoms = [s for s in symptoms if s in disease_symptoms]
            
            # Calculate match percentage
            if len(disease_symptoms) > 0:
                match_percentage = (len(matching_symptoms) / len(disease_symptoms)) * 100
            else:
                match_percentage = 0
                
            # Add random variation (to simulate ML prediction variations)
            variation = random.uniform(-5, 5)
            match_percentage = max(0, min(100, match_percentage + variation))
            
            # Penalize for having symptoms not associated with the disease
            extra_symptoms = [s for s in symptoms if s not in disease_symptoms]
            penalty = len(extra_symptoms) * 5  # 5% penalty per extra symptom
            match_percentage = max(0, match_percentage - penalty)
            
            results[disease] = match_percentage
            
        return results
        
    def diagnose(self):
        if not self.selected_symptoms:
            messagebox.showwarning("Warning", "Please select at least one symptom")
            return
        
        # Calculate disease probabilities
        probabilities = self.calculate_disease_probability(self.selected_symptoms)
        
        # Sort diseases by probability
        sorted_diseases = sorted(probabilities.items(), key=lambda x: x[1], reverse=True)
        
        # Get top 3 predictions
        top_diseases = sorted_diseases[:3]
        
        # Display results
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        
        self.result_text.insert(tk.END, "Diagnosis Results:\n\n", "heading")
        
        for i, (disease, prob) in enumerate(top_diseases):
            self.result_text.insert(tk.END, f"{i+1}. {disease} - {prob:.1f}% probability\n\n", "disease")
            
            # Add treatment information for the most likely disease
            if i == 0:
                treatment = self.disease_treatments.get(disease, {})
                medicines = treatment.get("medicines", ["Consult a doctor for appropriate medication"])
                advice = treatment.get("advice", "Consult a healthcare professional for proper diagnosis and treatment.")
                
                self.result_text.insert(tk.END, "Recommended Treatment:\n", "subheading")
                self.result_text.insert(tk.END, "Medicines:\n", "subheading")
                for med in medicines:
                    self.result_text.insert(tk.END, f"• {med}\n", "bullet")
                
                self.result_text.insert(tk.END, "\nAdvice:\n", "subheading")
                self.result_text.insert(tk.END, f"{advice}\n\n", "normal")
        
        self.result_text.insert(tk.END, "DISCLAIMER: This is not a substitute for professional medical advice. " +
                              "Please consult a healthcare provider for proper diagnosis and treatment.", "disclaimer")
        
        # Configure tags
        self.result_text.tag_configure("heading", font=("Arial", 12, "bold"))
        self.result_text.tag_configure("subheading", font=("Arial", 11, "bold"))
        self.result_text.tag_configure("disease", font=("Arial", 11))
        self.result_text.tag_configure("bullet", font=("Arial", 10))
        self.result_text.tag_configure("normal", font=("Arial", 10))
        self.result_text.tag_configure("disclaimer", font=("Arial", 9, "italic"), foreground="red")
        
        self.result_text.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = MedicalDiagnosisSystem(root)
    root.mainloop()