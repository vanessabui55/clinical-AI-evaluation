# In conventional order, standard library imports (built in to python) come first, followed by third-party imports (installed via pip), then your own project-specific imports come last.

import os

import pandas as pd

script_dir = os.path.dirname(os.path.abspath(__file__)) # Get the directory where this script is located. "Find the folder that contains this running script (analyze_cases.py)
df = pd.read_csv(os.path.join(script_dir, "clinical_cases.csv")) #Take that folder you just found, and look for a file named clinical_cases.csv inside it


# df = pd.read_csv("clinical_cases.csv")  # This line is no longer needed since we are using the script directory path

#instead of saying "look for clinical_cases.csv in whatever folder we currently happen to be in" (which broke earlier), this says "look for clinical_cases.csv in the same folder as this script file itself" — which is always true, so it's a safer way to reference files in your own project folder. Alternatively, another more bandage solution to this is typing:  cd <path_to_script_directory> before running the script.

#-----------------------
# Step E reflection — limits of text-matching metrics (see Steps A-D below, and notes.md Q13 for the full version):
# The case-insensitive comparison in Step D only fixes near-misses caused by capitalization, like CASE031
# ("Hypertension" vs "hypertension") — everything else is still marked incorrect even though many of those
# answers aren't genuinely wrong, just incomplete (CASE032: "Type 2 Diabetes" vs "Diabetes"), reworded with
# an extra word (CASE034/035: "Albuterol" vs "Albuterol inhaler", "Penicillin" vs "Penicillin allergy"),
# abbreviated (CASE036: "No known allergies" vs "NKDA", CASE040: "Upper Respiratory Infection" vs "URI"), or
# expressed as an equivalent but differently-worded unit/term (CASE037: "2 weeks" vs "14 days", CASE038:
# "1 month" vs "4 weeks", CASE039: "Myocardial Infarction" vs "Heart attack"). These get flagged incorrect
# (a false negative on correctness) purely because exact/case-insensitive text matching can't recognize
# equivalent meaning. This is exactly why Week 3's exact_match(), completeness(), and (optionally) Week 5's
# semantic_match() exist as three complementary layers: (1) exact text match, (2) does the response contain
# the required key terms (completeness), and (3) does the response mean the same thing even with different
# wording (semantic/root similarity).

# Purpose: Learning about the structure and contents of the clinical cases dataframe

# Display the first 5 rows
print(df.head())

# Display basic information about the dataframe
print(df.info())

# Display summary statistics for numerical columns
print(df.describe())

# Display summary statistics for categorical columns
print(df.describe(include=['object']))

# ------------------------- STEP 1: Analyze correctness of AI responses (but only exact matches)

# Purpose: Analyze the correctness of AI responses. This is not entirely accurate at this point because the accuracy is calculated based on the 'is_correct' column, which only considers exact matches between the expected and AI responses. It does not account for partial correctness or other nuances in the responses.

df['is_correct'] = df['expected'] == df['ai_response']

# Option 1: Print the dataframe after adding the 'is_correct' column

print(df) # Print the dataframe after adding the 'is_correct' column; normally in this type, often when the dataframe is large, only the first few rows would be shown. And often when the inside text are long, they might be truncated in the display in the terminal.

# Option 2: Ensure all columns and the full width of the dataframe are displayed when printing

pd.set_option('display.max_columns', None) # Ensure all columns are displayed when printing the dataframe; this is useful when the dataframe has many columns that would otherwise be truncated in the terminal. See Q8 in notes.md for reference.
pd.set_option('display.width', None) # Ensure the display width is not limited, so that wide dataframes are fully visible in the terminal. See Q8 in notes.md for reference.
print(df) # Print the entire dataframe with all columns visible

# Option 3: Display only the 'case_id' and 'is_correct' columns to quickly check which cases were correctly answered by the AI

print(df[['case_id', 'is_correct']]) # print 2 columns: case_id and is_correct

# Conclusion: Option 1 and 2 allows you to view the entire dataframe with all columns visible, which is useful for thorough inspection of the data. Option 3 provides a quick way to check the correctness of AI responses without displaying the entire dataframe.

#-----------------------
# Purpose: Calculate overall accuracy of AI responses. 

accuracy = df['is_correct'].mean()*100 # Calculate the overall accuracy as a percentage. See Q9 in notes.md for reference.
print("Overall accuracy:", round(accuracy, 2), "%") # Print the overall accuracy rounded to 2 decimal places (e.g., 0.85 will be printed as 85.0 %) 

print(f"Overall accuracy: {accuracy:.2f}") # Print the overall accuracy rounded to 2 decimal places (e.g., 85.0 will be printed as 85.0)

#-----------------------
# Purpose: Further analysis or breakdown of AI response accuracy can be added here if needed.

category_accuracy = df.groupby('category')['is_correct'].mean()*100 # Calculate accuracy for each category as a percentage. Why mean? Because the mean of the boolean 'is_correct' column gives the proportion of correct responses, which represents the accuracy. See Q9 in notes.md for reference.
print("Category-wise accuracy:") # Print a header indicating that the following output will show accuracy for each category.

for category, acc in category_accuracy.items(): # Iterate over each category and its corresponding accuracy. Acc represents the accuracy for the current category. Acc is a temporary variable used to hold the accuracy value for printing.
    print(f"{category}: {round(acc, 2)}%") # Print the accuracy for the current category rounded to 2 decimal places. See Q10 in notes.md for reference.

# ------------------------- STEP 2: correctness of AI responses (more accurate compared to step 1 as it may consider partial correctness or other nuanced evaluation criteria)

# Inspect incorrect AI responses

incorrect_cases = df[df['is_correct'] == False] # Filter the dataframe to include only the cases where the AI response was incorrect.
print("Incorrect AI responses:") # Print a header indicating that the following output will show incorrect AI responses.
print(incorrect_cases) # Print the dataframe containing only the incorrect AI responses.

# Generate a new column 'correct_normalized' that checks for case-insensitive correctness of AI responses. This helps to account for cases where the AI response is correct but differs in letter casing from the expected response.

df["correct_normalized"] = (

df["expected"].str.strip().str.lower() # Normalize the expected response by stripping leading/trailing whitespace and converting to lowercase.

== df["ai_response"].str.strip().str.lower() # Normalize the AI response similarly and compare it with the normalized expected response.

)

normalized_accuracy = df["correct_normalized"].mean() * 100 # Calculate the overall accuracy considering case-insensitive correctness.

print("Case-insensitive accuracy:", round(normalized_accuracy, 2), "%")




