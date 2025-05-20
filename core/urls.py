from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    #path('test/', views.test_view, name='test_view'),
    #path('test-stats/', views.test_stats_view, name='test_stats_view'),
    path('history/', views.diary_history_view, name='diary_history_view'),
    path('api/diary-data/', views.diary_data_api, name='diary_data_api'),
    path('charts/', views.chart_view, name='charts_view'),
]