from django.contrib import admin
from .models import Book

class BookAdmin(admin.ModelAdmin):
    list_display = ("name", "author")
    prepopulated_fields = {"slug": ("name",)}
    
admin.site.register(Book, BookAdmin)