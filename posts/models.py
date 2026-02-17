from django.db import models
class Headline(models.Model):
    headline=models.CharField(max_length=300)

class Localnews(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField()
    image=models.ImageField(upload_to='blog_images/') 

class Event(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField()
    Time=models.DateTimeField()
    image=models.ImageField(upload_to='blog_images/')

class Politics(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField()
    image=models.ImageField(upload_to='blog_images/')    