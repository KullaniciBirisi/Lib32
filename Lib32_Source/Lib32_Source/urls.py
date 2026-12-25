from django.contrib import admin
from django.urls import include,path

urlpatterns = [
    path('', include('Lib32_Books.urls')),
    path('admin/', admin.site.urls),
]