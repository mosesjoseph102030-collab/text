from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Quest(models.Model):
    """A mystical quest containing ritual tasks"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quests')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, help_text="What must be achieved?")
    element = models.CharField(max_length=20, choices=[
        ('fire', '🔥 Fire'),
        ('water', '💧 Water'),
        ('earth', '🌍 Earth'),
        ('air', '💨 Air'),
        ('spirit', '✨ Spirit'),
    ], default='spirit')
    created_at = models.DateTimeField(auto_now_add=True)
    deadline = models.DateTimeField(null=True, blank=True, help_text="When the ritual expires")
    completed = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    @property
    def progress(self):
        total = self.tasks.count()
        if total == 0:
            return 0
        done = self.tasks.filter(completed=True).count()
        return int((done / total) * 100)

    @property
    def is_expired(self):
        if self.deadline and timezone.now() > self.deadline:
            return True
        return False

    def __str__(self):
        return f"{self.get_element_display()} {self.title}"


class Task(models.Model):
    """Individual ritual task within a quest"""
    quest = models.ForeignKey(Quest, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"{'✓' if self.completed else '○'} {self.title}"