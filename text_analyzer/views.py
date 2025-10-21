from django.shortcuts import render
from django.http import JsonResponse
import re
from collections import Counter
import json


def word_frequency_analysis(text):
    cleaned_text = re.sub(r'[^\w\s]', '', text).lower()
    words = cleaned_text.split()
    words = [word for word in words if len(word) >= 3]
    word_count = Counter(words)
    return word_count.most_common(10)  # топ-10 слов


def analyze_text(request):
    if request.method == 'POST' and request.FILES.get('text_file'):
        # Обработка загруженного файла
        uploaded_file = request.FILES['text_file']
        text = uploaded_file.read().decode('utf-8')

        # Анализ текста
        results = word_frequency_analysis(text)

        # Подготовка данных для Google Charts
        chart_data = [['Слово', 'Частота']]
        for word, frequency in results:
            chart_data.append([word, frequency])

        context = {
            'chart_data_json': json.dumps(chart_data, ensure_ascii=False),
            'results': results,
            'file_uploaded': True
        }

        return render(request, 'analysis.html', context)

    context = {
        'file_uploaded': False,
        'chart_data_json': json.dumps([['Слово', 'Частота']], ensure_ascii=False)
    }
    return render(request, 'analysis.html', context)