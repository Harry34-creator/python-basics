import numpy as np

# Step 2: Open the CSV file
file = open(r"C:\Users\HomePC\Desktop\Loan_prediction_dataset.csv", 'r')

# Step 3: Load loan amounts using genfromtxt (comma-separated)
data = np.genfromtxt(file, delimiter=',', skip_header=1, usecols=8, invalid_raise=False)

# Close the file
file.close()

# Remove missing values (NaN)
loan_amounts = data[~np.isnan(data)]

# Calculate statistics
print(f'Mean:               {np.mean(loan_amounts):.2f}')
print(f'Median:             {np.median(loan_amounts):.2f}')
print(f'Standard Deviation: {np.std(loan_amounts):.2f}')