import matplotlib.pyplot as plt
import pandas as pd

# Load the CSV files into dataframes
df_base = pd.read_csv('score_dqn_plot_base.csv')
df_new = pd.read_csv('score_dqn_plot_new.csv')

# Extract the relevant data
base_data_sorted = df_base[['accept_rate', 'idle_time']].sort_values(by='accept_rate')
new_data_sorted = df_new[['accept_rate', 'idle_time']].sort_values(by='accept_rate')

# Plotting parameters
color_base = 'red'
color_new = 'blue'

# Create the plot
plt.figure(figsize=(10, 6))

# Plotting the base algorithm data with green color and circle markers
plt.plot(base_data_sorted['accept_rate'], base_data_sorted['idle_time'], 'o-', color=color_base, label='MHRS_base')

# Plotting the new algorithm data with blue color and square markers
plt.plot(new_data_sorted['accept_rate'], new_data_sorted['idle_time'], 's-', color=color_new, label='MHRS_modified')

# Set plot title and labels
plt.title('Average idle time per request for different accept rate.')
plt.xlabel('Accept Rate')
plt.ylabel('Idle Time (min)')

# Set the legend to the upper left corner
plt.legend(loc='upper right')

# Add grid to the plot
plt.grid(True)

# Display the plot
plt.show()
