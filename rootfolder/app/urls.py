from . import views

from django.urls import path

urlpatterns = [

    path('library/', views.home, name = 'home'),
    path('library/view_detail/<int:id>/', views.view_detail, name = 'view_detail'),

    path('library/book/', views.book, name = 'book'),

    path('library/author/', views.author, name = 'author'),
    path('library/author/author_book/<int:author_id>/', views.author_book, name = 'author_book'),

    path('library/contact/', views.contact, name = 'contact'),
    
    path('library/dropdown/<int:category_id>/', views.dropdown, name = 'dropdown'),
    path('library/search/', views.search, name='search'),
    path('library/login/', views.login, name = 'login'),

]