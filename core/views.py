from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import DiaryEntry
from django.shortcuts import render, redirect
from django.utils.timezone import now
from .forms import DiaryEntryForm
from .models import DiaryEntry
from django.core.serializers.json import DjangoJSONEncoder
from collections import Counter
import json


SYMPTOM_TRANSLATIONS = {
    "anxiety": "Тревога",
    "panic": "Паника",
    "flashbacks": "Флэшбэки",
    "irritability": "Раздражительность",
    "insomnia": "Бессонница",
    "sense_of_danger": "Ощущение опасности",
    "detachment": "Отстранённость",
    "concentration": "Трудности с концентрацией",
    "none": "Ничего из перечисленного",
    "danger": "Опасность"
}

COPING_TRANSLATIONS = {
    "music": "Музыка",
    "walk": "Прогулка",
    "talk": "Разговор",
    "other": "Другое",
}

def home_view(request):
    if request.user.is_authenticated:
        today = now().date()
        existing = DiaryEntry.objects.filter(user=request.user, date=today).first()
        if existing:
            entries = DiaryEntry.objects.filter(user=request.user).order_by('date')
            graph_data = {
                'dates': [entry.date.strftime('%Y-%m-%d') for entry in entries],
                'mood': [entry.mood for entry in entries],
                'stress': [entry.stress_level for entry in entries],
            }
            return render(request, 'core/home.html', {
                'already_filled': True,
                'graph_data': json.dumps(graph_data, cls=DjangoJSONEncoder),
            })
        if request.method == 'POST':
            form = DiaryEntryForm(request.POST)
            if form.is_valid():
                entry = form.save(commit=False)
                entry.user = request.user
                entry.save()
                return render(request, 'core/home.html', {'saved': True})
        else:
            form = DiaryEntryForm()
        return render(request, 'core/home.html', {'form': form})
    else:
        return render(request, 'core/home.html')

def test_stats_view(request):
    return render(request, 'core/test_stats.html')

def diary_history_view(request):
    return render(request, 'core/diary_history.html')


@login_required
def diary_data_api(request):
    entries = DiaryEntry.objects.filter(user=request.user).order_by('date')
    data = {
        'dates': [entry.date.strftime('%Y-%m-%d') for entry in entries],
        'mood': [entry.mood for entry in entries],
        'stress': [entry.stress_level for entry in entries],
    }
    return JsonResponse(data)

@login_required
def chart_view(request):
    entries = DiaryEntry.objects.filter(user=request.user).order_by('date')

    # Данные для графиков настроения и стресса
    graph_data = {
        "dates": [entry.date.strftime("%d.%m") for entry in entries],
        "mood": [entry.mood for entry in entries],
        "stress": [entry.stress_level for entry in entries],
    }

    # Подсчёт coping_methods
    methods_counter = Counter()
    for entry in entries:
        for method in entry.coping_methods:
            translated = COPING_TRANSLATIONS.get(method, method)
            methods_counter[translated] += 1

    coping_chart_data = {
    "labels": list(methods_counter.keys()),
    "counts": list(methods_counter.values())
    }

    # Список для выбора дат и дневниковые записи
    diary_by_date = {
        e.date.strftime("%Y-%m-%d"): {
            "thoughts": e.thoughts,
            "coping_other": e.coping_other
        } for e in entries
    }
    entry_dates = list(diary_by_date.keys())

    # Подсчёт симптомов с переводами
    symptom_counter = Counter()
    nightmares_yes = 0
    suicidal_yes = 0

    for entry in entries:
        for s in entry.symptoms:
            translated = SYMPTOM_TRANSLATIONS.get(s, s)  # если нет в словаре — оставить как есть
            symptom_counter[translated] += 1

        if entry.nightmares:
            nightmares_yes += 1
        if entry.suicidal_thoughts:
            suicidal_yes += 1

    # Всего записей
    total_entries = len(entries)

    symptoms_data = {
        "labels": list(symptom_counter.keys()),
        "counts": list(symptom_counter.values()),
    }

    nightmares_data = {
        "labels": ["Да", "Нет"],
        "counts": [nightmares_yes, total_entries - nightmares_yes],
    }

    suicidal_data = {
        "labels": ["Да", "Нет"],
        "counts": [suicidal_yes, total_entries - suicidal_yes],
    }

    context = {
        "graph_data": json.dumps(graph_data, cls=DjangoJSONEncoder),
        "coping_data": json.dumps(coping_chart_data),
        "entries_by_date": json.dumps(diary_by_date),
        "entry_dates": entry_dates,
        "symptoms_data": json.dumps(symptoms_data),
        "nightmares_data": json.dumps(nightmares_data),
        "suicidal_data": json.dumps(suicidal_data),
    }

    return render(request, "core/charts.html", context)
