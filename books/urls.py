from django.urls import path
from .views import (
    BookListView,
    BookDetailView,
    ReadingSessionCreateView,
    BookNoteCreateView,
    DashboardView,
)

app_name = 'books'

urlpatterns = [
    path('', BookListView.as_view(), name='book-list'),
    path('book/<int:pk>/', BookDetailView.as_view(), name='book-detail'),
    path('reading-session/add/', ReadingSessionCreateView.as_view(), name='reading-session-create'),
    path('book-note/add/', BookNoteCreateView.as_view(), name='book-note-create'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
]
