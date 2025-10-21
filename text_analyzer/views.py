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
    return word_count.most_common(10), words  # возвращаем также все слова


def analyze_text(request):
    specific_word_count = None
    searched_word = ""

    if request.method == 'POST':
        # Обработка загруженного файла
        if request.FILES.get('text_file'):
            uploaded_file = request.FILES['text_file']
            text = uploaded_file.read().decode('utf-8')

            # Анализ текста
            results, all_words = word_frequency_analysis(text)
            request.session['all_words'] = all_words  # сохраняем слова в сессии

            # Подготовка данных для Google Charts
            chart_data = [['Слово', 'Частота']]
            for word, frequency in results:
                chart_data.append([word, frequency])

            context = {
                'chart_data_json': json.dumps(chart_data, ensure_ascii=False),
                'results': results,
                'file_uploaded': True,
                'specific_word_count': specific_word_count,
                'searched_word': searched_word,
                'total_words': len(all_words),
                'unique_words': len(set(all_words))
            }

            return render(request, 'analysis.html', context)

        # Обработка поиска конкретного слова
        elif request.POST.get('search_word'):
            searched_word = request.POST.get('search_word').strip().lower()
            all_words = request.session.get('all_words', [])

            if all_words and searched_word:
                # Подсчет конкретного слова
                specific_word_count = all_words.count(searched_word)

                # Получаем топ-10 слов для графиков
                word_count = Counter(all_words)
                results = word_count.most_common(10)

                chart_data = [['Слово', 'Частота']]
                for word, frequency in results:
                    chart_data.append([word, frequency])

                context = {
                    'chart_data_json': json.dumps(chart_data, ensure_ascii=False),
                    'results': results,
                    'file_uploaded': True,
                    'specific_word_count': specific_word_count,
                    'searched_word': searched_word,
                    'total_words': len(all_words),
                    'unique_words': len(set(all_words))
                }

                return render(request, 'analysis.html', context)

    # GET запрос - показываем пустую страницу
    context = {
        'file_uploaded': False,
        'chart_data_json': json.dumps([['Слово', 'Частота']], ensure_ascii=False),
        'specific_word_count': specific_word_count,
        'searched_word': searched_word
    }
    return render(request, 'analysis.html', context)