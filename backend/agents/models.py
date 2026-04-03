from django.db import models

# Create your models here.
from django.conf import settings
from django.db import models


class Agent(models.Model):
    TONE_CHOICES = [
        ("professional", "Professional"),
        ("friendly", "Friendly"),
        ("formal", "Formal"),
        ("casual", "Casual"),
        ("technical", "Technical"),
    ]

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="agents"
    )
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    system_prompt = models.TextField()
    tone = models.CharField(max_length=20, choices=TONE_CHOICES, default="professional")
    model_name = models.CharField(max_length=50, default="gpt-4o-mini")
    temperature = models.FloatField(default=0.7)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.owner.username})"
