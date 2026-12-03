# from django.db import router
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()


urlpatterns = [
    path('', include(router.urls)),
    path('fortune/', views.FortuneView.as_view(), name="fortune"),
    path('random/range/', views.RangeRandomView.as_view(), name='random-range'),
    path('random/list/', views.ListRandomView.as_view(), name='random-list'),
    path('poems/random/', views.RandomPoemView.as_view()),
    path('poems/author/', views.AuthorPoemView.as_view()),
    path('poems/theme/', views.ThemePoemView.as_view()),
    path('poems/', views.PoemsListView.as_view()),
    path('authors/', views.AuthorsListView.as_view()),
    path('themes/', views.ThemesView.as_view()),
    path('authors/poems/', views.AuthorPoemsListView.as_view()),
    path('themes/poems/', views.ThemePoemsListView.as_view()),
]
