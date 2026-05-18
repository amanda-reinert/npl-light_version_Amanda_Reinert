from transformers import pipeline

def run_transformer(texts_test):
    clf = pipeline(
        "sentiment-analysis",
        model="distilbert-base-uncased-finetuned-sst-2-english"
    )
    
    results = clf(list(texts_test), truncation=True)
    
    # Mapping: POSITIVE (Spam) wird zu 1, NEGATIVE (Ham) zu 0
    return [1 if res["label"] == "POSITIVE" else 0 for res in results]