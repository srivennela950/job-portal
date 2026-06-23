from django.contrib import admin
from .models import User, Company, Job,Application

admin.site.register(User)
admin.site.register(Company)
admin.site.register(Job)
admin.site.register(Application)