from django.contrib import admin
from admin_app.models import BookDB,CategoryDB

# Register your models here.
admin.site.register(BookDB)
admin.site.register(CategoryDB)
