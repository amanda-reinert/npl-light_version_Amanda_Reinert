# NLP Homework - Pipeline Comparison

Dieses Projekt vergleicht einen klassischen ML-Ansatz mit einem vortrainierten Transformer.

## Dataset Information
* Name: SMS Spam Collection
* Quelle: https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip
* Lizenz: Creative Commons Attribution 4.0 International (CC BY 4.0)
* Download-Datum: Mai 2026
* Beschreibung: Der Datensatz wurde für diese Pipeline auf ein Subsample von 4'000 Trainings- und 1'000 Testbeispielen gekürzt, um eine schnelle Ausführung zu gewährleisten.

## Ausführung via Docker

Um die gesamte Pipeline reproduzierbar auszuführen und die Ergebnisse anzuzeigen, reichen diese zwei Befehle:

docker build -t nlp-hw .
docker run --rm nlp-hw