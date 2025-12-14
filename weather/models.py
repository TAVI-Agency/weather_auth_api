from django.db import models
from django.contrib.auth.models import User

class SearchHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE) # [cite: 31]
    city = models.CharField(max_length=100)                  # [cite: 32]
    temperature = models.FloatField()                        # [cite: 34]
    timestamp = models.DateTimeField(auto_now_add=True)      # [cite: 33]

    def __str__(self):
        return f"{self.user.username} - {self.city}"