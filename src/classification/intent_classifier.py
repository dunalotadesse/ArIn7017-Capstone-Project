
from pathlib import Path
import joblib


class IntentClassifier:
    def __init__(self, model_path):
        self.model_path = Path(model_path)

        if not self.model_path.exists():
            raise FileNotFoundError(
                f"Intent model not found: {self.model_path}"
            )

        self.model = joblib.load(self.model_path)

        if not hasattr(self.model, "predict_proba"):
            raise TypeError(
                "Classifier must support predict_proba."
            )

        self.classes = list(self.model.classes_)

    def classify(self, query):
        if not isinstance(query, str) or not query.strip():
            raise ValueError(
                "Query must be a non-empty string."
            )

        probabilities = self.model.predict_proba(
            [query.strip()]
        )[0]

        predicted_index = probabilities.argmax()

        probability_by_class = {
            label: float(probability)
            for label, probability in zip(
                self.classes, probabilities
            )
        }

        return {
            "predicted_intent": self.classes[predicted_index],
            "confidence": float(probabilities[predicted_index]),
            "probabilities": probability_by_class
        }
