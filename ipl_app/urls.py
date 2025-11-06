from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/matches_per_year/', views.matches_per_year),
    path('api/matches_won/', views.matches_won),
    path('api/extra_runs/<int:year>/', views.extra_runs),
    path('api/top_bowlers/<int:year>/', views.top_economical_bowlers),
]
