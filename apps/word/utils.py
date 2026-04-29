import re
from docx import Document
from openpyxl import Workbook

def extract_text_from_docx(file):
    doc = Document(file)
    full_text = []

    for para in doc.paragraphs:
        text = para.text.strip()
        if text:
            full_text.append(text)

    return "\n".join(full_text)

def parse_questions(text: str):
    questions = []

    pattern = r'(\d+\.\s.*?)(?=\n\d+\.|\Z)'
    matches = re.findall(pattern, text, re.DOTALL)

    for block in matches:
        lines = [l.strip() for l in block.strip().split("\n") if l.strip()]

        if not lines:
            continue

        question = re.sub(r'^\d+\.\s*', '', lines[0])

        options = {}
        correct_answer = None

        for line in lines[1:]:
            line = line.strip()

            opt_match = re.match(r'([A-D])\s*[\)\.\.\-]?\s*(.+)', line)
            if opt_match:
                key, value = opt_match.groups()
                options[key] = value.strip()

            ans_match = re.match(r'Javob:\s*([A-D])', line)
            if ans_match:
                correct_answer = ans_match.group(1)

        if correct_answer and options:
            questions.append({
                "savol": question,
                "options": options,
                "correct": correct_answer
            })

    return questions

def create_excel(data):
    wb = Workbook()
    ws = wb.active
    ws.title = "Testlar"

    ws.append(["Savol", "A", "B", "C", "D"])

    for item in data:
        options = item["options"]
        correct_key = item["correct"]

        # to‘g‘ri javob
        correct_text = options.get(correct_key, "")

        # noto‘g‘ri javoblar
        wrong = []
        for key in ["A", "B", "C", "D"]:
            if key != correct_key:
                wrong.append(options.get(key, ""))

        # 3 ta qilib to‘ldiramiz
        while len(wrong) < 3:
            wrong.append("")

        ws.append([
            item["savol"],
            correct_text,  # A = to‘g‘ri javob
            wrong[0],      # B
            wrong[1],      # C
            wrong[2],      # D
        ])

    return wb