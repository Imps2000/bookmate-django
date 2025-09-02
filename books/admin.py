from django.contrib import admin
from .models import Book, ReadingSession, BookNote, ReadingGoal

class BookNoteInline(admin.TabularInline):
    model = BookNote
    extra = 1

class ReadingSessionInline(admin.TabularInline):
    model = ReadingSession
    extra = 1

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'publisher', 'category')
    list_filter = ('category', 'publisher')
    search_fields = ('title', 'author', 'isbn')
    inlines = [ReadingSessionInline, BookNoteInline]

@admin.register(ReadingSession)
class ReadingSessionAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'status', 'current_page', 'last_read_date')
    list_filter = ('status', 'user')
    search_fields = ('book__title', 'user__username')

@admin.register(BookNote)
class BookNoteAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'page', 'is_highlight')
    list_filter = ('is_highlight', 'user')
    search_fields = ('book__title', 'user__username', 'content')

@admin.register(ReadingGoal)
class ReadingGoalAdmin(admin.ModelAdmin):
    list_display = ('user', 'year', 'month', 'goal_count', 'completed_count')
    list_filter = ('year', 'month', 'user')
    search_fields = ('user__username',)