from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name = "home"),
    path('<slug:slug>', views.book_details, name = "details"),
    path('filter-book/', views.filter_book, name = "filter_book"),
    path('errror/', views.error_page, name = "errror")
]