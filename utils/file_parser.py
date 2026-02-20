import pandas as pd
from pypdf import PdfReader

def load_file(file):
    if file.name.endswith(".pdf"):
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text
    elif file.name.endswith(".csv"):
        df = pd.read_csv(file)
        return df.to_string()
    else:
        return file.read().decode("utf-8")