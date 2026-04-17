import PyPDF2
import re
import json

class SecurityExamTokenizer:
    def __init__(self):
        self.data = []

    def tokenize(self, text):
        # Split the text into blocks starting with "Question la"
        pattern = r'(Question \d+\.)'
        parts = re.split(pattern, text)
        for i in range(1, len(parts), 2):
            q_header = parts[i]
            q_content = parts[i+1] if i+1 < len(parts) else ""

            # 1. Extract the Question text
            q_split = re.split(r'\s*\((?:[A-D])\)\s*', q_content, maxsplit=1)
            question_text = q_split[0].strip()

            # 2. Extract Options
            options = []
            opt_matches = re.findall(r'\(([A-D])\)\s*(.*?)(?=\s*\([A-D]\)|Explanation \d+\.|$)', q_content, re.DOTALL)
            for opt_letter, opt_text in opt_matches:
                options.append({
                    "label": opt_letter,
                    "text": opt_text.strip()
                })

            # 3. Extract Answer and Explanation
            explanation_match = re.search(r'Explanation \d+\.\s*Correct Answer:\s*([A-D])\.\s*(.*)', q_content, re.DOTALL)

            if explanation_match:
                correct_letter = explanation_match.group(1)
                full_explanation = explanation_match.group(2).strip()

                # Find the actual text of the correct answer from the options list
                correct_answer_text = next((opt['text'] for opt in options if opt['label'] == correct_letter), "")

                self.data.append({
                    "question": question_text,
                "options": options,
                    "answer": correct_answer_text,
                    "explanation": full_explanation
                })

    def to_json(self):
        return json.dumps(self.data, indent=4)

def extract_text_from_pdf(pdf_path):
    text = ""
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text

def main():
    INPUT_PDF = "exam.pdf"
    OUTPUT_JSON = "output.json"

    print("Extracting text... (this may take a moment for 3000+ questions)")
    raw_text = extract_text_from_pdf(INPUT_PDF)

    # Initialize the tokenizer
    tokenizer = SecurityExamTokenizer()
    # Tokenize the extracted text
    print("Parsing questions and matching answers...")
    tokenizer.tokenize(raw_text)

    with open(OUTPUT_JSON, 'w', encoding='utf-8') as f:
        f.write(tokenizer.to_json())

    print(f"Done! Extracted valid questions with answers to {OUTPUT_JSON}")

try:
    import PyPDF2
except ImportError:
    import os
    os.system('pip install PyPDF2')
if __name__ == "__main__":
    main()