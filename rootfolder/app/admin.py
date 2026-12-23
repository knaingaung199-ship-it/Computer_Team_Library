from django.contrib import admin

from .models import News, Category, Author, Contact

# Register your models here.
admin.site.register(News)
admin.site.register(Category)
admin.site.register(Author)
admin.site.register(Contact)
