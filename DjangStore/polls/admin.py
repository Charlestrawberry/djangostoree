from django.contrib import admin
# Make the poll app modifiable in the admin¶
# But where’s our poll app? It’s not displayed on the admin index page.

# Only one more thing to do: we need to tell the admin that Question objects have an admin interface

# Register your models here.
from .models import Question  #Question is form the class models.py

admin.site.register(Question)


