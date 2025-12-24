from services.extractor import extract_info

def test_extraction_email():
    text = "Voici mon cv, contactez moi sur test@gmail.com"
    result = extract_info(text)
    assert result["email"] == "test@gmail.com" [cite: 91]

def test_extraction_phone():
    text = "Mon numéro est le +33 6 12 34 56 78"
    result = extract_info(text)
    assert "+33 6 12 34 56 78" in result["phone"] [cite: 93]

def test_extraction_degree():
    text = "Diplôme : Master en Informatique à Paris"
    result = extract_info(text)
    assert result["degree"] == "Master" [cite: 95]