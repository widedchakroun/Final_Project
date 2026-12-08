# @agamveer singh sansoe, wided chakroun, helene xia-wong
# final project


# imports
import csv
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression


# defining load function with parameter filename
def  load_data(filename):
    # initial data list
    raw_data = []

    try:
        with open(filename, 'r') as file:
            reader = csv.reader(file)

            # error handling for if csv file is empty
            try:

                next(reader) # skip header
            except StopIteration:
                print("Empty CSV file")
                return raw_data

            for row in reader: # append each row of data into raw_data list
                raw_data.append(row)

        return raw_data # return raw data in list
        # error handling
    except FileNotFoundError: # error handling for unfound csv file
        print("File not found")
        return raw_data # return empty list



# define processing data function with parameter raw data
def process_data(raw_data):

    # intial lists
    cleaned_data = []
    age_set = []
    bmi_set = []

    for i in range(0,10000): # iterating through first 10000 observatioons

        # valid data if blank entries are not found
        valid_data = True

        # iterating through each column of each row
        for j in range(len(raw_data[i])):
            # if column has an empty string, disregard observation
            if raw_data[i][j] == "":
                print(f"Blank data found")
                valid_data = False
                break
            else:
                # strip data
                raw_data[i][j] = raw_data[i][j].strip()
        # continue to next row if row has a blank entry
        if valid_data == False:
            continue


        # checking if age is between 0 and 100 years old
        age_check = False

        # convert age to float type
        age = float(raw_data[i][1])
        if age <= 100 and age >= 0:
            age_check = True

        # checking whether bmi is a negative value
        bmi_check = True
        bmi = float(raw_data[i][5])

        if bmi <= 0:
            bmi_check = False

        # checking for all tests
        if valid_data == True and age_check == True and bmi_check == True:

            # append if data passes all tests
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
    # returning cleaned data
    return age_set,bmi_set

def model_data(x, y):
    #Reshaping data to polynomial model
    x_2d = np.asarray(x).reshape(-1, 1)
    poly = PolynomialFeatures(degree=2, include_bias=False)
    x_poly = poly.fit_transform(x_2d)
    model = LinearRegression()
    model.fit(x_poly, y)
    #make predictions
    new_x = np.array([[11]])
    new_x_poly = poly.transform(new_x)
    new_prediction = model.predict(new_x_poly)
    #polynomial r2 value
    poly_r2 = model.score(x_poly, y)
    #reshaping to linear model and finding linear r2 value
    linear_model = LinearRegression()
    linear_model.fit(x_2d, y)
    linear_r2 = linear_model.score(x_2d, y)
    return f"Prediction for X=11: {new_prediction[0]:.2f}\nPolynomial r2 = {poly_r2:.4f}\nLinear r2 = {linear_r2:.4f}"


def plot_data(x, y):
        x_arr = np.asarray(x)
        y_arr = np.asarray(y)

        # 1. Scatter plot
        plt.figure()
        plt.scatter(x_arr, y_arr, label="Age vs BMI")
        plt.title("Scatter plot: BMI against Age")
        plt.xlabel("Age (years)")
        plt.ylabel("BMI (kg/m²)")
        plt.legend()

        # 2. KDE plot
        plt.figure(figsize=(8, 5))
        sns.kdeplot(x=y_arr, fill=True, clip=(0, 100))
        plt.title("BMI Density Curve (1D KDE)")
        plt.xlabel("BMI (kg/m²) ")
        plt.ylabel("Probability Density")

        # 3. Linear regression line
        x = x_arr.reshape(-1, 1)
        model = LinearRegression()
        model.fit(x, y_arr)

        #predicted values if the data followed the linear regression line perfectly
        y_pred_linear = model.predict(x)
        plt.figure()
        plt.scatter(x_arr, y_arr, alpha=0.2, s=10, label="Data Points")
        plt.plot(x_arr, y_pred_linear, color="orange", linewidth=2, label="Regression Line")
        plt.xlabel("Age (years)")
        plt.ylabel("BMI (kg/m²)")
        plt.title("Linear regression: BMI against age")
        plt.legend()

        return  model, y_pred_linear

def fit_poly_bmi (age_set, bmi_set, degree=2):
    #polynomial regression curve 2nd degree, age vs bmi # y = b0 + b1*x + b2*x**2

    # convert age and BMI lists to numpy arrays
    x = np.array(age_set, dtype=float).reshape(-1, 1)
    y = np.array(bmi_set, dtype=float)

    #polynomial features
    poly = PolynomialFeatures(degree=2, include_bias=False)
    x_poly = poly.fit_transform(x)          #X becomes [X, X**2]

    #fit linear regression on transformed features
    model = LinearRegression()
    model.fit(x_poly, y)

    #predictions using training data
    y_pred_poly = model.predict(x_poly)

    x_smooth = np.linspace(x.min(), x.max(), 200).reshape(-1, 1)
    y_smooth = model.predict(poly.transform(x_smooth))

    return x_smooth.flatten(), y_smooth, y_pred_poly, model

def plot_poly_curve(age_set, bmi_set, x_smooth, y_smooth, degree=2):

    # set dimensions to 8x5 inches
    plt.figure(figsize=(8,5))

    # scatter plot with orignal age and BMI observations
    plt.scatter(age_set, bmi_set, color="royalblue", alpha=0.3, label="Actual Data")
    plt.plot(x_smooth, y_smooth, color="crimson", linewidth=2.5, label="Polynomial Regression (Degree 2)")
    # adding title
    plt.title("Polynomial Regression (Degree 2): BMI vs Age")

    # labels
    plt.xlabel("Age (years)")
    plt.ylabel("BMI (kg/m^2)")

    # adjusting grid, legend and spacing
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()



def save_results(age_set,bmi_set,y_pred_poly,y_pred_linear,filename):


    with open(filename, "w") as file:

        # write CSV headers
        file.write("Age, BMI, Polynomial Predicted BMI, Linear Predicted BMI\n")

        # write observations

        for i in range(len(age_set)):
            file.write(f"{age_set[i]}, {bmi_set[i]}, {y_pred_poly[i]},{y_pred_linear[i]}\n")

        print(f"Results saved")



def main():
    # recieve data in list format
    data = load_data("diabetes_prediction_dataset.csv")
    # Handling for missing file or empty csv file
    if data == []:
        return None

    # call function to clean dataset and recieve cleaned list of age and bmi
    age_set, bmi_set = process_data(data)

    # regression analysis and display r2 values
    modeled = model_data(age_set, bmi_set)
    print(modeled)


    # generate plots (scatter and KDE) and linear regression line
    # calling function returns model and predicted linear BMI values
    model, y_pred_linear = plot_data(age_set, bmi_set)

    # Second degree polynomial regression
    # return predicted polynomial BMI values
    x_smooth, y_smooth, y_pred_poly, model = fit_poly_bmi(age_set, bmi_set, degree=2)

    # plot polynomial curve
    plot_poly_curve(age_set, bmi_set, x_smooth, y_smooth, degree=2)

    # call function to save graph data and both regression predictions into new CSV file
    save_results(age_set, bmi_set,y_pred_poly,y_pred_linear,"Results.csv",)

    plt.show()

main()