import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file
data = pd.read_csv('both_perturb_result.csv')

# Filter relevant models
models = ['Code LLAMA', 'Gemini', 'StarCoder-TA','WizardCoder','StarChat-β','Mixtral','MagiCoder']
perturbation_percent = 'Perturbation %'

# Plot the datax
#plt.figure(figsize=(10, 8))
plt.figure(figsize=(8, 6))

# Plotting each model's accuracy for 0% and 50% perturbation
for model in models:
    plt.plot(data[perturbation_percent], data[model], marker='o', label=model)

# Adding labels and legend
plt.xlabel('Perturbation %')
plt.ylabel('MPCAccuracy')
# plt.legend(loc='best')
# Adding a legend to distinguish the models, positioned above the plot
plt.legend(loc='upper center', bbox_to_anchor=(0.5, 1.16), ncol=3, frameon=False)
plt.grid(True)

# Show the plot
plt.show()
