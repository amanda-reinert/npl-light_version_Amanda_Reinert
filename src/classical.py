from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

def train_classical(X_train, y_train, X_test):
    vec = TfidfVectorizer(max_features=20000, ngram_range=(1, 2))
    X_train_vec = vec.fit_transform(X_train) #für die trainingsdaten
    X_test_vec = vec.transform(X_test) #für die testdaten
    
    clf = LogisticRegression(max_iter=1000)
    clf.fit(X_train_vec, y_train)
    
    return clf.predict(X_test_vec) #Vorhersage