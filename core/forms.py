from django import forms
from .models import DiaryEntry

SYMPTOMS_CHOICES = [
    ('anxiety', 'Тревога'),
    ('panic', 'Паника'),
    ('flashbacks', 'Флэшбэки'),
    ('irritability', 'Раздражительность'),
    ('insomnia', 'Бессонница'),
    ('danger', 'Ощущение опасности'),
    ('detachment', 'Отстранённость'),
    ('concentration', 'Трудности с концентрацией'),
    ('none', 'Ничего из перечисленного'),
]

COPING_CHOICES = [
    ('breathing', 'Дыхательные упражнения'),
    ('music', 'Музыка'),
    ('talk', 'Разговор с близким'),
    ('walk', 'Прогулка'),
    ('meditation', 'Медитация'),
    ('therapy', 'Терапевтические техники'),
    ('other', 'Другое'),
]

YES_NO_CHOICES = (
    (True, "Да"),
    (False, "Нет"),
)

class DiaryEntryForm(forms.ModelForm):
    symptoms = forms.MultipleChoiceField(
        choices=SYMPTOMS_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        label="Что ты чувствовал(а) сегодня?"
    )
    coping_methods = forms.MultipleChoiceField(
        choices=COPING_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        label="Что тебе помогло?"
    )
    mood = forms.IntegerField(
        min_value=1,
        max_value=10,
        widget=forms.NumberInput(attrs={'type': 'range', 'id': 'mood-range', 'list': 'tickmarks-mood'}),
        label="Настроение"
    )
    stress_level = forms.IntegerField(
        min_value=0,
        max_value=10,
        widget=forms.NumberInput(attrs={'type': 'range', 'id': 'stress-range', 'list': 'tickmarks-stress'}),
        label="Уровень стресса"
    )
    #triggers = forms.CharField(
     #   widget=forms.Textarea(attrs={'class': 'textarea'}),
      #  required=False,
       # label="Триггеры"
   # )
    coping_other = forms.CharField(
        widget=forms.Textarea(attrs={'class': 'textarea'}),
        required=False,
        label="Другое (что помогло)"
    )
    nightmares = forms.TypedChoiceField(
        choices=YES_NO_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect,
        label="Были ли кошмары этой ночью?"
    )

    suicidal_thoughts = forms.TypedChoiceField(
        choices=YES_NO_CHOICES,
        coerce=lambda x: x == 'True',
        widget=forms.RadioSelect,
        label="Были ли суицидальные мысли сегодня?"
    )
    thoughts = forms.CharField(
        widget=forms.Textarea(attrs={'class': 'textarea'}),
        required=False,
        label="Мысли"
    )

    class Meta:
        model = DiaryEntry
        # Удаляем поле 'for_therapist' из формы
        #fields = ['mood', 'symptoms', 'triggers', 'stress_level', 'coping_methods', 'coping_other', 'nightmares', 'suicidal_thoughts', 'thoughts']
        fields = ['mood', 'symptoms', 'stress_level', 'coping_methods', 'coping_other', 'nightmares', 'suicidal_thoughts', 'thoughts']