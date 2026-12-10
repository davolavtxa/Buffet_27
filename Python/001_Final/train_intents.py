import json
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import joblib

with open("./intents.json") as file:
    data = json.load(file)["intents"]

X=[] # tag
Y=[] # patterns

for intent in data:
    for pattern in intent["patterns"]:
        X.append(intent["tag"])
        Y.append(pattern)

FILLER=["the","and","or","what","can","is","how","why","could","when",]

model = Pipeline([
    ("vectorizer",CountVectorizer(stop_words = FILLER)),
    ("classifier", MultinomialNB(alpha=0.1))
])

model.fit(Y,X)

joblib.dump(model,"./intents.pkl")
print("Job done!")