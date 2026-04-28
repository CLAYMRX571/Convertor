import re
from docx import Document
from openpyxl import Workbook
from io import BytesIO
from django.http import HttpResponse
from django.shortcuts import render
import os

def upload_word(request):
    if request.method == "POST" and request.FILES.get("file"):
        file = request.FILES["file"]
        original_name = os.path.splitext(file.name)[0]

        doc = Document(file)

        # 📌 Word text yig‘ish
        text = "\n".join(
            p.text.strip()
            for p in doc.paragraphs
            if p.text and p.text.strip()
        )

        pattern = r'(\d+)\.\s*(.*?)\s*A\)\s*(.*?)\s*B\)\s*(.*?)\s*C\)\s*(.*?)\s*D\)\s*(.*?)\s*Javob:\s*(\w)'

        matches = re.findall(pattern, text, re.DOTALL)

        wb = Workbook()
        ws = wb.active

        ws.append([
            "Savol",
            "To‘g‘ri javob",
            "Noto‘g‘ri 1",
            "Noto‘g‘ri 2",
            "Noto‘g‘ri 3"
        ])

        if not matches:
            ws.append(["FORMAT XATO: Word mos emas", "", "", "", ""])
        else:
            for m in matches:
                num, question, A, B, C, D, correct = m

                options = {
                    "A": A.strip(),
                    "B": B.strip(),
                    "C": C.strip(),
                    "D": D.strip()
                }

                correct = correct.strip().upper()

                correct_answer_text = options.get(correct, "")

                # ❌ noto‘g‘ri javoblar
                wrong_answers = [v for k, v in options.items() if k != correct]

                ws.append([
                    question.strip(),             
                    correct_answer_text,         
                    wrong_answers[0] if len(wrong_answers) > 0 else "",
                    wrong_answers[1] if len(wrong_answers) > 1 else "",
                    wrong_answers[2] if len(wrong_answers) > 2 else ""
                ])

        output = BytesIO()
        wb.save(output)
        output.seek(0)

        response = HttpResponse(
            output.read(),
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

        response["Content-Disposition"] = f'attachment; filename="{original_name}.xlsx"'

        return response

    return render(request, "index.html")