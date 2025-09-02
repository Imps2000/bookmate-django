from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Book, ReadingSession, BookNote, ReadingGoal

class BookListView(LoginRequiredMixin, ListView):
    model = ReadingSession
    template_name = 'books/book_list.html'
    context_object_name = 'reading_sessions'

    def get_queryset(self):
        return ReadingSession.objects.filter(user=self.request.user)

class BookDetailView(LoginRequiredMixin, UserPassesTestMixin, DetailView):
    model = Book
    template_name = 'books/book_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['reading_session'] = ReadingSession.objects.filter(user=self.request.user, book=self.object).first()
        context['notes'] = BookNote.objects.filter(user=self.request.user, book=self.object)
        return context

    def test_func(self):
        book = self.get_object()
        return ReadingSession.objects.filter(user=self.request.user, book=book).exists()

class ReadingSessionCreateView(LoginRequiredMixin, CreateView):
    model = ReadingSession
    fields = ['book', 'status']
    template_name = 'books/reading_session_form.html'
    success_url = reverse_lazy('book-list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class BookNoteCreateView(LoginRequiredMixin, CreateView):
    model = BookNote
    fields = ['book', 'page', 'content', 'is_highlight']
    template_name = 'books/book_note_form.html'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('book-detail', kwargs={'pk': self.object.book.pk})

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'books/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        
        # Reading goals
        context['reading_goals'] = ReadingGoal.objects.filter(user=user)
        
        # Reading status
        context['completed_books'] = ReadingSession.objects.filter(user=user, status='completed').count()
        context['reading_books'] = ReadingSession.objects.filter(user=user, status='reading').count()
        context['on_hold_books'] = ReadingSession.objects.filter(user=user, status='on-hold').count()
        
        return context