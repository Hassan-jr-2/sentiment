import torch


import runpod
from runpod.serverless.utils import rp_upload, rp_cleanup
from runpod.serverless.utils.rp_validator import validate

from rp_schemas import INPUT_SCHEMA

from transformers import pipeline


# python rp_handler.py --rp_serve_api

@torch.inference_mode()
def sentiment_model(job):
    '''
     Sentiment Analysis Model
    '''
    job_input = job["input"]

    # Input validation
    validated_input = validate(job_input, INPUT_SCHEMA)

    if 'errors' in validated_input:
        return {"error": validated_input['errors']}
    job_input = validated_input['validated_input']

    sentiments = job_input['sentiments']

    polarity_classifier = pipeline("text-classification", model='Hassanjr/sentiment_polarity', return_all_scores=True)
    emotion_classifier = pipeline("text-classification", model='Hassanjr/sentiment_emotion', return_all_scores=True)

    polarity_predictions = [polarity_classifier(sentence)[0] for sentence in sentiments]
    # sadness (0), joy (1), love (2), anger (3), fear (4), surprise (5).
    emotion_predictions = [emotion_classifier(sentence)[0] for sentence in sentiments]

    return {
        "polarity": polarity_predictions,
        "emotion": emotion_predictions,
    }


runpod.serverless.start({"handler": sentiment_model})
