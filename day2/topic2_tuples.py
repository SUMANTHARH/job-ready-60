model_result = ("XGBoost", 0.85, 0.80, 0.82)  # (model_name, accuracy, precision, recall)

model_name, accuracy, precision, recall = model_result  # Unpacking the tuple into individual variables

print(f"Model: {model_name} | Accuracy: {accuracy} | Precision: {precision} | Recall: {recall}")  # Printing the model name and its metrics