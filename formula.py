import zipfile
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# Step 1: Extract ZIP file
# -------------------------------
zip_file = "cambridge_physics_formulas.zip"  # your downloaded ZIP
extract_folder = "physics_formulas"

if not os.path.exists(extract_folder):
    os.makedirs(extract_folder)

with zipfile.ZipFile(zip_file, 'r') as zip_ref:
    zip_ref.extractall(extract_folder)

print("ZIP file extracted successfully!")

# -------------------------------
# Step 2: Load CSV file
# -------------------------------
# Update this if your CSV file inside ZIP has a different name
csv_files = [f for f in os.listdir(extract_folder) if f.endswith(".csv")]
if not csv_files:
    print("No CSV file found in the ZIP!")
    exit()

formula_file = os.path.join(extract_folder, csv_files[0])
df = pd.read_csv(formula_file)

# -------------------------------
# Step 3: Display formula sheet
# -------------------------------
print("\n===== Physics Formula Sheet =====")
for idx, row in df.iterrows():
    print(f"{row['ID']}. {row['Name']}")

choice = int(input("Select a formula by ID: "))
selected = df[df['ID'] == choice].iloc[0]

formula_name = selected['Name']
variables = selected['Variables'].split(",")
formula_expr = selected['Formula']

print(f"\nSelected: {formula_name}")
print(f"Variables needed: {variables}")

# -------------------------------
# Step 4: Calculate / Plot
# -------------------------------
mode = input("Do you want to plot over a range? (yes/no): ").lower()

if mode == "yes" and len(variables) > 1:
    var_to_vary = input(f"Which variable do you want to vary for plot? {variables}: ")
    start = float(input(f"Enter start value for {var_to_vary}: "))
    end = float(input(f"Enter end value for {var_to_vary}: "))
    steps = int(input("Enter number of steps: "))
    var_range = np.linspace(start, end, steps)

    # Get constant values for other variables
    constants = {}
    for v in variables:
        if v != var_to_vary:
            constants[v] = float(input(f"Enter value for {v}: "))

    results = []
    for val in var_range:
        local_vars = {var_to_vary: val, **constants}
        result = eval(formula_expr, {}, local_vars)
        results.append(result)

    # Plot
    plt.plot(var_range, results, color='blue')
    plt.title(f"{formula_name} vs {var_to_vary}")
    plt.xlabel(var_to_vary)
    plt.ylabel("Result")
    plt.grid(True)
    plt.show()

else:
    # Single calculation
    inputs = {}
    for v in variables:
        val = float(input(f"Enter value for {v}: "))
        inputs[v] = val
    result = eval(formula_expr, {}, inputs)
    print(f"\n{formula_name} = {result:.4f}")


