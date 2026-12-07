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
    y_lin_pred = linear_model.predict(x_2d)

    '''return f"Prediction for X=11: {new_prediction[0]:.2f}\nPolynomial r2 = {poly_r2:.4f}\nLinear r2 = {linear_r2:.4f}\ny_lin_pred"'''        #not sure if this is needed
    return y_lin_pred        #need this to save data later



def plot_data(X, y):
        x_arr = np.asarray(X)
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
        sns.kdeplot(x=np.asarray(bmi_set), fill=True, clip=(0, 100))
        plt.title("BMI Density Curve (1D KDE)")
        plt.xlabel("BMI (kg/m²) ")
        plt.ylabel("Probability Density")
        plt.show()

        # 3. Linear regression line
        X = x_arr.reshape(-1, 1)

        model = LinearRegression()
        model.fit(X, y_arr)

        y_pred = model.predict(X)
        plt.scatter(x_arr, y_arr, alpha=0.2, s=10, label="Data Points")
        plt.plot(x_arr, y_pred, color="orange", linewidth=2, label="Regression Line")
        plt.xlabel("Age (years)")
        plt.ylabel("BMI (kg/m²)")
        plt.title("Linear regression: BMI against age")
        plt.legend()
        plt.show()

# y = b0 + b1*x + b2*x**2

def fit_poly_bmi (age_set, bmi_set, degree=2):
    #polynomial regression curve 2nd degree, age vs bmi
    X = np.array(age_set, dtype=float).reshape(-1,1)
    y = np.array(bmi_set, dtype=float)

    #polynomial features...
    poly = PolynomialFeatures(degree=2, include_bias=False)
    X_poly = poly.fit_transform(X)          #X becomes [X, X**2]

    #fit linear regression on transformed features
    poly_model = LinearRegression()
    poly_model.fit(X_poly, y)

    #predictions using training data
    y_poly_pred = poly_model.predict(X_poly)

    X_smooth = np.linspace(X.min(), X.max(), 200).reshape(-1, 1)
    y_smooth = poly_model.predict(poly.transform(X_smooth))

    return X_smooth.flatten(), y_smooth, y_poly_pred, poly_model

def plot_poly_curve(age_set, bmi_set, x_smooth, y_smooth, degree=2):
    plt.figure(figsize=(8,5))
    plt.scatter(age_set, bmi_set, color="royalblue", alpha=0.3, label="Actual Data")
    plt.plot(x_smooth, y_smooth, color="crimson", linewidth=2.5, label="Polynomial Regression (Degree 2)")
    plt.title("Polynomial Regression: BMI vs Age")
    plt.xlabel("Age")
    plt.ylabel("BMI")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.show()

plot_data(age_set, bmi_set)

x_smooth, y_smooth, y_poly_pred, poly_model = fit_poly_bmi(age_set, bmi_set, degree=2)
plot_poly_curve(age_set, bmi_set, x_smooth, y_smooth, degree=2)


"""SAVE TO CSV"""

def save_results(age_set, bmi_set, y_lin_pred, y_poly_pred, filename="results.csv"):            #filename can be changed
    with open(filename, "w", newline='') as file:
        file.write("Age,Actual_BMI,Linear_prediction_BMI,Polynomial2_prediction_BMI\n")
        for age, bmi, lin_p, poly_p in zip(age_set, bmi_set, y_lin_pred, y_poly_pred):
            file.write(f"{float(age)},{float(bmi):.2f},{float(lin_p):.4f},{float(poly_p):.4f}\n")
    print(f"Results saved to {filename}")

y_lin_pred = model_data(age_set, bmi_set)
save_results(age_set, bmi_set, y_lin_pred, y_poly_pred, filename="results.csv")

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
