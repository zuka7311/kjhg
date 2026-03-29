from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField()

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField()
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.title


class Tag(models.Model):
    name = models.CharField()
    posts = models.ManyToManyField(Post, related_name="tags")

    def __str__(self):
        return self.name
