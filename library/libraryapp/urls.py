"""
URL configuration for library project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    
    path('', views.home, name='home'),
    # librarian
    path('librarian/', views.librarian_dashboard, name='librarian-dashboard'),
    path('add-book/', views.add_book, name='add-book'),
    path('update-book/<int:book_id>/', views.update_book, name='update-book'),
    path('delete-book/<int:book_id>/', views.delete_book, name='delete-book'),
    # user actions
    path('user/', views.user_dashboard, name='user-dashboard'),
    path('borrow/<int:book_id>/', views.borrow_book, name='borrow-book'),
    path('return/<int:book_id>/', views.return_book, name='return-book'),
    
    
]

