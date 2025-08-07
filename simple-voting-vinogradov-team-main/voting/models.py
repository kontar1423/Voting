import time
from datetime import timezone, datetime

import django.contrib.auth.models
from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Voting(models.Model):
    author = models.ForeignKey(django.contrib.auth.models.User, on_delete=models.CASCADE)
    name = models.CharField(max_length=64)
    options = models.TextField()  # ["первый", "второй", "третий"]
    created = models.DateTimeField(default=datetime.now())
    votes = models.TextField()  # [1, 2, 3]

    # настройки
    comments_enabled = models.BooleanField(default=True)


class Comment(models.Model):
    voting_id = models.ForeignKey(Voting, on_delete=models.CASCADE)
    author = models.ForeignKey(django.contrib.auth.models.User, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)  # YYYY-MM-DD
    comment_text = models.TextField()  # "Какой-то комментарий"