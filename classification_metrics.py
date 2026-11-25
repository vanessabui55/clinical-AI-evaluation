# Classification metrics calculation example for AI evaluation
#Example: Allergy mention detection

# Actual / Predicted	
# Actually Yes	TP = 8	FN = 2
# Actually No	FP = 3	TN = 7

tp = 8
fn = 2
fp = 3
tn = 7

# Calculate accuracy
accuracy = (tp + tn) / (tp + tn + fp + fn)
print("Accuracy:", round(accuracy, 2))

# Calculate precision
precision = tp / (tp + fp)
print("Precision:", round(precision, 2))

# Calculate recall
recall = tp / (tp + fn)
print("Recall:", round(recall, 2))

# Calculate F1 score
f1_score = 2 * (precision * recall) / (precision + recall)
print("F1 Score:", round(f1_score, 2))