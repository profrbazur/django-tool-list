from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('', lambda request: redirect('tools/')),   # ✅ add this line
    path('admin/', admin.site.urls),
    path('', include('codechallenge2.urls')),
]
