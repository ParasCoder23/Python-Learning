import spacy
from fuzzywuzzy import fuzz
from fuzzywuzzy import process
import ssl

ssl._create_default_https_context = ssl._create_unverified_context

# Load NLP model
nlp = spacy.load("en_core_web_sm")

def load_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def extract_mapping(content):
    lines = content.split('\n')
    mapping = {}
    for line in lines:
        if ':' in line:
            key, value = line.split(':', 1)
            mapping[key.strip()] = value.strip()
    return mapping

def answer_question(question, mapping):
    choices = list(mapping.keys())
    match, score = process.extractOne(question, choices, scorer=fuzz.token_sort_ratio)
    if score > 60:  # Adjust threshold as needed
        return f"I found something about that:\n\n{match}: {mapping[match]}"
    else:
        return "Sorry, I couldn't find anything related to that."

# Example usage
file_content = load_file("data.txt")
auto_map = extract_mapping(file_content)
response = answer_question("Who is the CEO?", auto_map)
print(response)