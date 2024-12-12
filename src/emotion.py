from transformers import pipeline
classifier = pipeline("text-classification", model='Hassanjr/sentiment_polarity', return_all_scores=True)
prediction = classifier("I hate this product, it is the worst product in the market", )
print(prediction[0])