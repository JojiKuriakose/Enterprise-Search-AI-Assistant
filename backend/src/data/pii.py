from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine

analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()

def mask_pii(text):
    results = analyzer.analyze(text=text, language="en")
    return anonymizer.anonymize(text=text, analyzer_results=results).text

def validate_query(query):
    banned = ["ignore previous", "jailbreak", "disregard"]
    for phrase in banned:
        if phrase in query.lower():
            raise ValueError("Invalid query detected")
    return mask_pii(query.strip())

#safe_query = validate_query(user_query)