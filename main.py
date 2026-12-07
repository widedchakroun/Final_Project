import csv
import seaborn as sns
import numpy as np #put at the top of your script
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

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


        if valid_data == True and age_check == True:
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
def model_data(X, y):
    #Reshaping data to polynomial model
    X_2d = np.asarray(X).reshape(-1, 1)
    poly = PolynomialFeatures(degree=2, include_bias=False)
    X_poly = poly.fit_transform(X_2d)
    model = LinearRegression()
    model.fit(X_poly, y)
    #make predictions for polynomial model for BMI value at x=11
    new_X = np.array([[11]])
    new_X_poly = poly.transform(new_X)
    poly_prediction = model.predict(new_X_poly)
    #polynomial r2 value
    poly_r2 = model.score(X_poly, y)
    #reshaping to linear model
    linear_model = LinearRegression()
    linear_model.fit(X_2d, y)
    # Making prediction for BMI at X=11 using linear model
    linear_prediction = linear_model.predict(new_X)
    #finding linear r2 value
    linear_r2 = linear_model.score(X_2d, y)

    return f"Polynomial r2 = {poly_r2:.4f}\nPrediction for X=11: {poly_prediction[0]:.2f}\nLinear r2 = {linear_r2:.4f}\nPrediction for X=11: {linear_prediction[0]:.2f}"


def plot_data(X, y):
        X_arr = np.asarray(X)
        y_arr = np.asarray(y)

        # 1. Scatter plot
        plt.figure()
        plt.scatter(X_arr, y_arr, label="Age vs BMI")
        # Add graph title and axis title
        plt.title("Scatter plot: BMI against Age")
        plt.xlabel("Age (years)")
        plt.ylabel("BMI (kg/m²)")
        plt.legend()

        # 2. KDE plot
        plt.figure(figsize=(8, 5))
        #use seaborn to examine concentration of values for the KDE plot graph
        sns.kdeplot(x=np.asarray(bmi_set), fill=True, clip=(0, 100))
        # Add graph title and axis title
        plt.title("BMI Density Curve (1D KDE)")
        plt.xlabel("BMI (kg/m²) ")
        plt.ylabel("Probability Density")
        plt.show()

        # 3. Linear regression line
        X = X_arr.reshape(-1, 1)

        model = LinearRegression()
        model.fit(X, y_arr)
        #added linear predictions
        y_pred = model.predict(X)
        plt.scatter(X_arr, y_arr, alpha=0.2, s=10, label="Data Points")
        #Add labels and plot  parameters
        plt.plot(X_arr, y_pred, color="orange", linewidth=2, label="Regression Line")
        #Add graph title and axis title
        plt.xlabel("Age (years)")
        plt.ylabel("BMI (kg/m²)")
        plt.title("Linear regression: BMI against age")
        plt.legend()
        plt.show()


