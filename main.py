import csv


# teksnaoiwtnaionet
#pgipnewiognag

opppmpmpna
pwfn
mpnpninonon
^niononpç
nipn

# test test g
wlap[fk[awf[oaj
[wfg
aojgoaj]]]]
[oajow[faopinwf]]

[kwpnapn
 anoogpnagef]
def  load_data(filename):

    # initial data list
    raw_data = []

    try:
        with open(filename, 'r') as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                raw_data.append(row)

        return raw_data
        # error handling
    except FileNotFoundError:
        print("File not found")
        return raw_data

# test

data=load_data("diabetes_prediction_dataset.csv")
print(data)
#

def process_data(raw_data):
    cleaned_data = []
    duplicates = []
    age_set = []
    bmi_set = []

   # for i in range(len(raw_data)):
    for i in range(1,10000):
        valid_data = True
        for j in range(len(raw_data[i])):
            if raw_data[i][j] == "":
                print(f"Blank data found")
                valid_data = False
                break
            else:
                # strip data
                raw_data[i][j] = raw_data[i][j].strip()




        # duplication check
        # duplicate = False
        #
        # for k in range(len(cleaned_data)):
        #     if raw_data[i] == cleaned_data[k]:
        #         print("duplicate found")
        #         duplicate = True
        #         break

        age_check = False
        age = float(raw_data[i][1])
        if age < 100 and age >= 0:
            age_check = True


        if valid_data == True and duplicate == False and age_check == True:
            cleaned_data.append(raw_data[i])
            gender,age,hypertension,heart_disease,smoking_history,bmi,hba1c_level,blood_glucose_level,diabetes = raw_data[i]

            # retrieve specfic values

            # age list
            age = float(age)
            age_set.append(age)


            # bmi list
            bmi = float(bmi)
            bmi_set.append(bmi)



        else:
            continue

    return age_set,bmi_set
age_set,bmi_set = process_data(data)
print(age_set)
print(bmi_set)





# def model_data():
#  pass
# def plot_data(data):
#  """Generate the required visualizations."""
#  pass
# def save_results(data):
#  """Save the results to a CSV file."""
#  pass
# def main():
#  data = load_data()
#  processed = process_data(data)
#  modeled = model_data(processed)
#  plot_data(modeled)
#  save_results(modeled)
# main()
