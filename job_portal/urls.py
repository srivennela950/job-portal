from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('', lambda request: redirect('/admin_module/')),
    path('admin/', admin.site.urls),
    path('admin_module/', include('admin_module.urls')),
]