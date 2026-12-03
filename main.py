import csv

def load_data(filename):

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
  return None

# test
#
# data=load_data("diabetes_prediction_dataset.csv")
# print(data)
#

def process_data(data):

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