# 04. Trial Participant Eligibility Screener
# OBJECTIVE
# Preliminarily assess whether a participant meets all the eligibility
# criteria of a fictional clinical trial protocol.
#
# SPECIFICATIONS AND RULES
#
# 1. Collect age in years, weight in kg, height in cm, pregnancy status (yes/no),
# participation in another trial within the last 30 days (yes/no),
# and informed consent (yes/no).
# 2. For this simulation, the inclusion criteria are:
# age between 18 and 65 years inclusive;
# weight between 50 and 100 kg inclusive;
# BMI between 18.5 and 30.0 inclusive;
# informed consent = yes.
# 3. The exclusion criteria are: pregnancy = yes OR participation in another trial
# within the last 30 days = yes.
# 4. Calculate BMI = weight in kg / (height in meters × height in meters).
# Height and weight must be greater than zero.
# 5. Check all criteria without stopping at the first failed condition.
# Record every reason for ineligibility.
# 6. Display ELIGIBLE only if all criteria are met; otherwise, display NOT
# ELIGIBLE and provide a complete list of all unmet criteria.
# Specify that this is an educational simulation, not a clinical assessment.


def collect_patient_data():
    while True:
        """AGE COLLETING"""
        raw_age = input("Please insert your age in years. ")
        try:
            age = int(raw_age)
            if age <= 0:
                print("You have to insert a valid age (greater than 0 y.o.)")
            else:
                print(f"You declared you are {age} y.o.")
                break
        except ValueError:
            print("Must insert a number")

    while True:
        """COLLECT WEIGHT"""
        raw_weight = input("Insert your weight in Kgs. ").replace(",",".")
        try:
            weight = float(raw_weight)
            if weight <= 0:
                print("You have to insert a valid number")
            else:
                print(f"You declared you weight {weight} Kgs")
                break
        except ValueError:
            print("You have to insert a valid number")

    while True:
        """COLLECT HEIGHT"""
        raw_height = input("Insert your height in cm. ").replace(",", ".")
        try:
            height = float(raw_height)
            if height <= 50:
                print("You have to insert a valid number, greater than 50 cm")
            else:
                print(f"You declared you height {height} cm")
                break
        except ValueError:
            print("You have to insert a valid number") #HE

    while True:
        """COLLECT PREGNANCY STATUS"""
        raw_preg = input("Are you pregnant at the moment? Type Y or N. ").lower().strip()
        if raw_preg == "y":
            print("You ARE currently PREGNANT")
            pregnancy_status = "YES"
            break
        elif raw_preg == "n":
            print("You ARE NOT currently PREGNANT")
            pregnancy_status = "NO"
            break
        else:
            print("You have to insert a valid choice.")

    while True:
        """COLLECT OTHER TRIALS STATUS"""
        raw_trial = input("Are you partecipating to other trials the moment?"
                          "Type Y or N. ").lower().strip()
        if raw_trial == "y":
            print("You ARE currently partecipating to other CT")
            trial_status = "YES"
            break
        elif raw_trial == "n":
            print("You ARE NOT currently partecipating to other CT")
            trial_status = "NO"
            break
        else:
            print("You have to insert a valid choice.")

    while True:
        """COLLECT INFORMED CONSENT STATUS"""
        raw_consent = input("Did you sign the informed consent form?"
                            "Type Y or N. ").lower().strip()
        if raw_consent == "y":
            print("You DID sign the informed consent")
            consent_status = "YES"
            break
        elif raw_consent == "n":
            print("You DID NOT sign the informed consent")
            consent_status = "NO"
            break
        else:
            print("You have to insert a valid choice.")



    return age, weight, height, pregnancy_status, trial_status, consent_status

def check_eligibility_criteria(age, weight, height, pregnancy, trial_partecipation, consent_signed):
    age_criteria = False
    weight_criteria = False
    BMI_criteria = False
    pregnancy_criteria = False
    trial_partecipation_criteria = False
    consent_signed_criteria = False

    if age >= 18 and age <= 65:
        age_criteria = True

    if weight >= 50 and weight <= 100:
        weight_criteria = True

    height_in_meters = height/100
    BMI = weight/(height_in_meters**2)
    if BMI >= 18.5 and BMI <= 30.0:
        BMI_criteria = True

    if pregnancy == "NO":
        pregnancy_criteria = True

    if trial_partecipation == "NO":
        trial_partecipation_criteria = True

    if consent_signed == "YES":
        consent_signed_criteria = True



    return age_criteria, weight_criteria, BMI_criteria, pregnancy_criteria, trial_partecipation_criteria, consent_signed_criteria

age, weight, height, pregnancy, trial_partecipation, consent_signed = collect_patient_data()
age_criteria, weight_criteria, BMI_criteria, pregnancy_criteria, trial_partecipation_criteria, consent_signed_criteria = check_eligibility_criteria(age, weight, height, pregnancy, trial_partecipation, consent_signed)

criteria_list = []
criteria_list.extend([age_criteria, weight_criteria, BMI_criteria, pregnancy_criteria, trial_partecipation_criteria, consent_signed_criteria])
if False in criteria_list:
    print("This candidate is NOT eligible for the CT.")
else:
    print("This candidate IT IS eligible for the CT.")

criteria = {
    "age": age_criteria,
    "weight": weight_criteria,
    "BMI": BMI_criteria,
    "pregnancy": pregnancy_criteria,
    "trial participation": trial_partecipation_criteria,
    "signed consent": consent_signed_criteria,
}

failed = [name for name, passed in criteria.items() if not passed]
for name in failed:
    print(f"This candidate DOES NOT meet the {name} criteria.")
