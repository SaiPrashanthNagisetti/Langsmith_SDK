from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer.entities import OperatorConfig

analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()

OPERATORS = {
    "EMAIL_ADDRESS": OperatorConfig("replace", {"new_value": "<EMAIL>"}),
    "PHONE_NUMBER": OperatorConfig("replace", {"new_value": "<PHONE>"}),
    "PERSON": OperatorConfig("replace", {"new_value": "<NAME>"}),
    "LOCATION": OperatorConfig("replace", {"new_value": "<LOCATION>"}),
    "DEFAULT": OperatorConfig("replace", {"new_value": "<REDACTED>"}),
}

def mask_text(value):
    if not isinstance(value, str) or not value.strip():
        return value

    results = analyzer.analyze(text=value, language="en")
    if not results:
        return value

    return anonymizer.anonymize(
        text=value,
        analyzer_results=results,
        operators=OPERATORS,
    ).text
