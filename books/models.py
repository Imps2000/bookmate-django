from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):
    isbn = models.CharField(max_length=13, unique=True)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    publisher = models.CharField(max_length=100)
    pages = models.IntegerField()
    category = models.CharField(max_length=50)

    def __str__(self):
        return self.title

class ReadingSession(models.Model):
    STATUS_CHOICES = [
        ('reading', 'Reading'),
        ('completed', 'Completed'),
        ('on-hold', 'On Hold'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='reading')
    current_page = models.IntegerField(default=0)
    start_date = models.DateField(auto_now_add=True)
    last_read_date = models.DateField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s session for {self.book.title}"

    def update_progress(self, page):
        self.current_page = page
        if self.current_page >= self.book.pages:
            self.status = 'completed'
        self.save()

class BookNote(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    page = models.IntegerField()
    content = models.TextField()
    is_highlight = models.BooleanField(default=False)

    def __str__(self):
        return f"Note on page {self.page} of {self.book.title} by {self.user.username}"

class ReadingGoal(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    year = models.IntegerField()
    month = models.IntegerField()
    goal_count = models.IntegerField()
    completed_count = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.user.username}'s goal for {self.year}-{self.month}"

    def update_progress(self):
        self.completed_count = ReadingSession.objects.filter(
            user=self.user,
            status='completed',
            last_read_date__year=self.year,
            last_read_date__month=self.month
        ).count()
        self.save()