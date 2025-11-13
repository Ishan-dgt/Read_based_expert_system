# Rule-Based Expert System for Basic Medical Diagnosis

def diagnose(symptoms):
    """Determine possible illness based on user symptoms."""
    
    # Knowledge base: rules
    if "fever" in symptoms and "cough" in symptoms and "sore throat" in symptoms:
        return "You may have the Flu 🤒"
    elif "runny nose" in symptoms and "sneezing" in symptoms and "itchy eyes" in symptoms:
        return "You may have an Allergy 🤧"
    elif "fever" in symptoms and "headache" in symptoms and "nausea" in symptoms:
        return "You may have a Migraine 🤕"
    elif "fever" in symptoms and "body ache" in symptoms and "fatigue" in symptoms:
        return "You may have a Viral Infection 🦠"
    elif "cough" in symptoms and "chest pain" in symptoms:
        return "You may have Bronchitis 🫁"
    else:
        return "Sorry, your symptoms do not match any known condition. Please consult a doctor. 👨‍⚕️"

# Main program: Inference Engine
print("=== Medical Diagnosis Expert System ===")
print("Enter your symptoms separated by commas (e.g., fever, cough, sore throat)")

# User input
user_input = input("Enter symptoms: ").lower()
symptom_list = [s.strip() for s in user_input.split(",")]

# Diagnose
result = diagnose(symptom_list)
print("\nDiagnosis:", result)
