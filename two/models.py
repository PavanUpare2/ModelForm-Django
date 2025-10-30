from django.db import models
from django.contrib.auth.models import User

class Blog(models.Model):
    anchor = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    title = models.CharField(max_length=34)
    date = models.DateField()

class Post(models.Model):
    anchor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    title = models.CharField(max_length=34)
    date = models.DateField()

class Books(models.Model):
    anchor = models.ManyToManyField(User)
    title = models.CharField(max_length=34)
    date = models.DateField()