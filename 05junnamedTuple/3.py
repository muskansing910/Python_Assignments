QUESTION 3: HOSPITAL PATIENT TRACKER
====================================

A hospital stores patient records for daily monitoring.

Fields:
patient_id, patient_name, age, disease

Requirements:

1. Read N patient records from the user and store them in a list of NamedTuples.

---

2. Display all patient details.

---

3. Display patients whose age is above 60 years.

---

4. Search for a patient using Patient ID.

---

5. Count the number of patients suffering from a particular disease.

---

Test Case:

Input:
Enter number of patients: 4

P101 Rajesh 65 Diabetes
P102 Suman 45 Fever
P103 Mohan 70 Diabetes
P104 Rita 35 Cold

Enter Patient ID: P103
Enter Disease: Diabetes

Expected Output:
Patient Found:
P103 Mohan 70 Diabetes

Patients Above 60:
P101 Rajesh 65 Diabetes
P103 Mohan 70 Diabetes

Patients with Diabetes:
2

=====================================================================
'''
=====================================================================
QUESTION 3: HOSPITAL PATIENT TRACKER
====================================

A hospital stores patient records for daily monitoring.

Fields:
patient_id, patient_name, age, disease

Requirements:

1. Read N patient records from the user and store them in a list of NamedTuples.

2. Display all patient details.

3. Display patients whose age is above 60 years.

4. Search for a patient using Patient ID.

5. Count the number of patients suffering from a particular disease.
=====================================================================
'''

from collections import namedtuple

Patient = namedtuple("Patient",
                     ["patient_id", "patient_name", "age", "disease"])

n = int(input("Enter number of patients: "))

patients = []

for i in range(n):
    print("\nEnter details of Patient", i + 1)

    pid = input("Enter Patient ID: ")
    name = input("Enter Patient Name: ")
    age = int(input("Enter Age: "))
    disease = input("Enter Disease: ")

    patients.append(
        Patient(pid, name, age, disease)
    )

# Display all patient details
print("\nAll Patient Details:")
for i in patients:
    print(i.patient_id, i.patient_name,
          i.age, i.disease)

# Search patient by ID
search_id = input("\nEnter Patient ID: ")

found = False

for i in patients:
    if i.patient_id == search_id:
        print("\nPatient Found:")
        print(i.patient_id, i.patient_name,
              i.age, i.disease)
        found = True
        break

if found == False:
    print("\nPatient Not Found")

# Display patients above 60 years
print("\nPatients Above 60:")

found = False

for i in patients:
    if i.age > 60:
        print(i.patient_id, i.patient_name,
              i.age, i.disease)
        found = True

if found == False:
    print("No patients above 60 years.")

# Count patients with a particular disease
disease_name = input("\nEnter Disease: ")

count = 0

for i in patients:
    if i.disease.lower() == disease_name.lower():
        count += 1

print("\nPatients with", disease_name + ":")
print(count)