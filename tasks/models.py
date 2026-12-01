from django.db import models


class Task(models.Model):

    PRIORITY = [
        ("L", "Low"),
        ("M", "Medium"),
        ("H", "High"),
    ]

    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    priority = models.CharField(
        max_length=1,
        choices=PRIORITY,
        default="M"
    )
    due_date = models.DateField(null=True, blank=True)
    is_done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["is_done", "due_date", "-created_at"]

    def __str__(self):
        return self.title