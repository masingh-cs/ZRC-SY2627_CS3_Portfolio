class Patient:
    def __init__(self, name, bill_amount):
        self.__name = name
        self.__bill_amount = bill_amount

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

    def get_bill_amount(self):
        return self.__bill_amount

    def set_bill_amount(self, bill_amount):
        self.__bill_amount = bill_amount

    def calculate_bill(self):
        return self.__bill_amount

    def display_patient_type(self):
        return "Regular Patient"


class SeniorPatient(Patient):
    def calculate_bill(self):
        return self.get_bill_amount() * 0.80

    def display_patient_type(self):
        return "Senior Citizen"


class PhilHealthPatient(Patient):
    def calculate_bill(self):
        return self.get_bill_amount() * 0.85

    def display_patient_type(self):
        return "PhilHealth Member"


print("Hospital Billing System")
print("------------------------")

patient1 = Patient("Juan Dela Cruz", 15000)

patient2 = SeniorPatient("Maria Santos", 15000)

patient3 = PhilHealthPatient("Pedro Reyes", 15000)

patients = [patient1, patient2, patient3]

for patient in patients:
    print()
    print("Patient Name:", patient.get_name())
    print("Patient Type:", patient.display_patient_type())
    print("Original Bill: ₱{:,.2f}".format(patient.get_bill_amount()))
    print("Final Bill: ₱{:,.2f}".format(patient.calculate_bill()))