from django.urls import path
from . import views

product_patterns = [
    #http://127.0.0.1:8000/products
    path('', views.products),
    #http://127.0.0.1:8000/products/new
    path('new', views.new),
    #http://127.0.0.1:8000/products/top
    path('top', views.top),
    #http://127.0.0.1:8000/products/info/1
    path('info/<int:id>', views.info),
    path('detail/', views.details),
]

users_patterns = [
    path('<int:id>', views.index),
    path('access/<int:age>', views.access),
    path('user_info', views.user_info),
    path("set", views.set),
    path("get", views.get),
]