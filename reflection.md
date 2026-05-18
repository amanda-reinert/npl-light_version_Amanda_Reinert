# Reflection

Der klassische Ansatz mit TF-IDF und Logistischer Regression funktioniert mit 97% Genauigkeit sehr gut. 
Es lauft schnell und lernt aus den Beispielen, dass Wörter wie "free" oder "win" fast immer Spam bedeuten. 

Das moderne Modell DistilBERT schneidet mit nur 55% Genauigkeit sehr schlecht ab. Das liegt daran, dass es laut Vorgabe nur für eine Stimmungsanalyse  eingestellt ist. Es prüft also nur, ob eine Nachricht fröhlich oder traurig klingt, und nicht, ob es Betrug ist. Weil Spam oft sehr positiv formuliert ist, markiert das Modell viel zu viele normale Nachrichten falsch.

Für diese Aufgabe ist die alte klassische Methode viel besser.