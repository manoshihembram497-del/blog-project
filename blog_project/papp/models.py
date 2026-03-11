from django.db import models
from datetime import datetime
from django.contrib.auth.models import User

# Create your models here.
class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=100)
    body = models.CharField(max_length=10000000)
    created_at = models.DateTimeField(default= datetime.now, blank = True)


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    body = models.CharField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
    # parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True)

def __str__ (self):
    return self.title
