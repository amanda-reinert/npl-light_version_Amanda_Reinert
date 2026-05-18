import pandas as pd
from src.load_data import prepare_data
from src.classical import train_classical
from src.transformer import run_transformer
from src.evaluate import evaluate_predictions

def main():
    print("Starte NLP-Pipeline...")
    
    # 1. Daten herunterladen und vorbereiten
    prepare_data()
    
    # 2. Aufbereitete Daten einlesen
    df_train = pd.read_csv("data/processed/train.csv")
    df_test = pd.read_csv("data/processed/test.csv")
    
    # Eventuelle NaN-Werte absichern
    df_train['text'] = df_train['text'].fillna("")
    df_test['text'] = df_test['text'].fillna("")

    # 3. Klassischen ML-Ansatz ausführen
    print("Starte klassischen ML-Ansatz...")
    preds_classical = train_classical(df_train['text'], df_train['label'], df_test['text'])
    
    # 4. Deep Learning Transformer ausführen
    print("Starte Transformer-Inference...")
    preds_transformer = run_transformer(df_test['text'])
    
    # 5. Auswertung und Bericht generieren
    print("Berechne Metriken...")
    evaluate_predictions(df_test['label'], preds_classical, preds_transformer)
    print("Pipeline erfolgreich beendet!")

if __name__ == "__main__":
    main()