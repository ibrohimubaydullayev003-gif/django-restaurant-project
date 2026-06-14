from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Food(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='foods')
    image = models.ImageField(upload_to='foods/')

    def __str__(self):
        return self.name


class Chef(models.Model):
    image = models.ImageField(upload_to='chefs/')
    full_name = models.CharField(max_length=150)
    position = models.CharField(max_length=100)

    def __str__(self):
        return self.full_name


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject


class About(models.Model):
    years = models.PositiveIntegerField()
    clients = models.PositiveIntegerField()
    awards = models.PositiveIntegerField()
    events = models.PositiveIntegerField()
    quality_food = models.PositiveIntegerField(
        help_text="Quality food percentage"
    )

    def __str__(self):
        return f"About ({self.years} years)"