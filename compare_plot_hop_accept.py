import matplotlib.pyplot as plt
import pandas as pd

# Load the CSV files into dataframes
df_base = pd.read_csv('score_dqn_plot_base.csv')
df_new = pd.read_csv('score_dqn_plot_new.csv')

# Extract the relevant data
base_data_sorted = df_base[['num_hops', 'accept_rate']].sort_values(by='num_hops')
new_data_sorted = df_new[['num_hops', 'accept_rate']].sort_values(by='num_hops')

# Plotting parameters
color_base = 'red'
color_new = 'blue'

# Create the plot
plt.figure(figsize=(10, 6))

# Plotting the base algorithm data with green color and circle markers
plt.plot(base_data_sorted['num_hops'], base_data_sorted['accept_rate'], 'o-', color=color_base, label='MHRS_base')

# Plotting the new algorithm data with blue color and square markers
plt.plot(new_data_sorted['num_hops'], new_data_sorted['accept_rate'], 's-', color=color_new, label='MHRS_modofied')

# Set plot title and labels
plt.title('Accept rate versus the average number of hops.')
plt.xlabel('No of Hops')
plt.ylabel('Accept Rate')

# Set the legend to the upper left corner
plt.legend(loc='upper right')

# Add grid to the plot
plt.grid(True)

# Display the plot
plt.show()
