# In conventional order, standard library imports (built in to python) come first, followed by third-party imports (installed via pip), then your own project-specific imports come last.

import os

import pandas as pd

script_dir = os.path.dirname(os.path.abspath(__file__)) # Get the directory where this script is located
df = pd.read_csv(os.path.join(script_dir, "clinical_cases.csv"))


# df = pd.read_csv("clinical_cases.csv")  # This line is no longer needed since we are using the script directory path

#instead of saying "look for clinical_cases.csv in whatever folder we currently happen to be in" (which broke earlier), this says "look for clinical_cases.csv in the same folder as this script file itself" — which is always true, so it's a safer way to reference files in your own project folder. Alternatively, another more bandage solution to this is typing:  cd <path_to_script_directory> before running the script.


# Display the first 5 rows
print(df.head())

# Display basic information about the dataframe
print(df.info())

# Display summary statistics for numerical columns
print(df.describe())

# Display summary statistics for categorical columns
print(df.describe(include=['object']))