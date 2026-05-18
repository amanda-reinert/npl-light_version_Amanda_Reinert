import os
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score

def evaluate_predictions(y_true, y_pred_class, y_pred_trans):
    acc_c = accuracy_score(y_true, y_pred_class)
    f1_c = f1_score(y_true, y_pred_class, average='macro')
    
    acc_t = accuracy_score(y_true, y_pred_trans)
    f1_t = f1_score(y_true, y_pred_trans, average='macro')
    
    # Ergebnistabelle aufbauen
    results = pd.DataFrame({
        "Approach": ["TF-IDF + Logistic Regression", "DistilBERT (pretrained, zero-shot)"],
        "Accuracy": [round(acc_c, 2), round(acc_t, 2)],
        "Macro F1": [round(f1_c, 2), round(f1_t, 2)]
    })
    
    # Als CSV-Datei abgespeichert unter data/results/results.csv
    os.makedirs("data/results", exist_ok=True)
    results.to_csv("data/results/results.csv", index=False)
    
    # Terminalausgabe für den Grader bei "docker run"
    print("\n=== VERGLEICHSERGEBNISSE ===")
    print(results.to_string(index=False))
    print("============================\n")