from django.contrib import admin

from main.models import Poem, Author, Theme

# Register your models here.

admin.site.register(Poem)
admin.site.register(Author)
admin.site.register(Theme)
