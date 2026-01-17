
from django.contrib import admin
from .models import Book

class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'publication_year')  # columns to show in the list
    list_filter = ('publication_year',)                     # filters in sidebar
    search_fields = ('title', 'author')                    # search bar fields

admin.site.register(Book, BookAdmin)
