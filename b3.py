print("=== DIGITAL MEDICAL RECORD & TRIAGE SYSTEM ===")

patient_name = input("Enter patient name: ")
patient_age = int(input("Enter patient age: "))

if patient_name.strip() == "":
    print("ERROR: Invalid patient name!")

elif patient_age < 0 or patient_age > 150:
    print("ERROR: Age is outside valid human range (0-150)!")

else:
    if patient_age < 6:
        triage = "PRIORITY: Pediatric patient - Send directly to Pediatrics Department."

    elif patient_age >= 80:
        triage = "PRIORITY: Elderly patient - Wheelchair support and transfer to Geriatrics Department."

    else:
        triage = "NORMAL CHECKUP: Please take a queue number and wait in the lobby."

    print("\n=== ELECTRONIC MEDICAL TICKET ===")
    print("Patient Name:", patient_name)
    print("Patient Age:", patient_age)
    print("Triage Result:", triage)