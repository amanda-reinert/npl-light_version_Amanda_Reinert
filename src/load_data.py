import os
import urllib.request
import zipfile
import pandas as pd
from sklearn.model_selection import train_test_split

def prepare_data():
    raw_dir = "data/raw" #Entpackt sie in data/raw
    processed_dir = "data/processed"
    os.makedirs(raw_dir, exist_ok=True)
    os.makedirs(processed_dir, exist_ok=True)

    #Holt SMS Daten über diesen Link
    url = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip" #5574 echte SMS-Nachrichten
    zip_path = os.path.join(raw_dir, "sms.zip")
    
    if not os.path.exists(os.path.join(raw_dir, "SMSSpamCollection")):
        print("Lade Datensatz von UCI herunter...")
        urllib.request.urlretrieve(url, zip_path)
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(raw_dir)
    
    df = pd.read_csv(os.path.join(raw_dir, "SMSSpamCollection"), sep='\t', names=['label', 'text'])
    df['label'] = df['label'].map({'ham': 0, 'spam': 1})

    # Split Train data: Subsampling. Da der gesamte Datensatz nur 5'574 Zeilen machen wir 4000 Train und 1000 Test
    df_train, df_test = train_test_split(
        df, 
        train_size=4000, 
        test_size=1000, 
        random_state=42, #Fixed Seed = results reproducible
        stratify=df['label']
    )

    df_train.to_csv(os.path.join(processed_dir, "train.csv"), index=False)
    df_test.to_csv(os.path.join(processed_dir, "test.csv"), index=False)
    print(f"Subsampling fertig. Train-Grösse: {len(df_train)}, Test-Grösse: {len(df_test)}")

if __name__ == "__main__":
    prepare_data()