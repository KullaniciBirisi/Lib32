from django.db import models

class Book(models.Model):
    name = models.CharField(max_length=255)
    original_name = models.CharField(max_length=255)
    
    author = models.CharField(max_length=255)
    translator = models.CharField(max_length=255)
    
    publish_date = models.DateField(max_length=255)
    publishing_house = models.CharField(max_length=255)
    
    page_count = models.CharField(max_length=255)
    
    is_borrowed = models.BooleanField(null = True)
    borrowing_time = models.DateField(null = True)
    returning_time = models.DateField(null = True)
    borrowing_person = models.CharField(null = True)
    
    back_cover_text = models.CharField(null = True)
    
    slug = models.SlugField(default="", null = False)
    
    def __str__(self):
        return f"{self.name}"