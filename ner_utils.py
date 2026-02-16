# ner_utils.py
import spacy

nlp = spacy.load("en_ner_bionlp13cg_md")

def extract_biomedical_entities(text):
    doc = nlp(text)
    return [(ent.text, ent.label_) for ent in doc.ents]
