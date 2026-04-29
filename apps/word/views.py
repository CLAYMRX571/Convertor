import os
import re
from io import BytesIO
from django.shortcuts import render
from django.http import HttpResponse
from .utils import extract_text_from_docx, parse_questions, create_excel

def clean_filename(filename):
    # Fayl nomidan kengaytmani olib tashlash
    name = os.path.splitext(filename)[0]

    # Bo‘sh joylarni _ ga almashtirish
    name = name.replace(" ", "_")

    # Faqat harf, raqam va _ qoldiramiz
    name = re.sub(r'[^A-Za-z0-9_\-]', '', name)

    # Juda uzun bo‘lsa kesamiz (ixtiyoriy)
    return name[:100] if name else "file"

def upload_docx(request):
    if request.method == "POST":
        file = request.FILES.get("file")

        if not file:
            return HttpResponse("Fayl tanlanmadi!")

        if not file.name.lower().endswith(".docx"):
            return HttpResponse("Faqat .docx yuklang!")

        # Tozalangan nom
        clean_name = clean_filename(file.name)
        new_filename = f"{clean_name}.xlsx"

        try:
            text = extract_text_from_docx(file)
            parsed = parse_questions(text)
            wb = create_excel(parsed)

            output = BytesIO()
            wb.save(output)
            output.seek(0)

            response = HttpResponse(output, content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
            response['Content-Disposition'] = f'attachment; filename="{new_filename}"'

            return response

        except Exception as e:
            return HttpResponse(f"Xatolik yuz berdi: {str(e)}")

    return render(request, "index.html")