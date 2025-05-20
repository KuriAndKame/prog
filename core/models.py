from django.db import models

# Create your models here.
from django.contrib.auth import get_user_model

User = get_user_model()

class DiaryEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True, unique_for_date='user')  # один раз в день
    mood = models.PositiveSmallIntegerField()  # от 1 до 10
    symptoms = models.JSONField()  # храним список
    #triggers = models.TextField(blank=True)
    stress_level = models.PositiveSmallIntegerField()  # от 0 до 10
    coping_methods = models.JSONField()
    coping_other = models.TextField(blank=True)
    thoughts = models.TextField(blank=True)
    nightmares = models.BooleanField(default=False, verbose_name="Наличие кошмаров")
    suicidal_thoughts = models.BooleanField(default=False, verbose_name="Наличие суицидальных мыслей")

    def __str__(self):
        return f"{self.user.email} – {self.date}"