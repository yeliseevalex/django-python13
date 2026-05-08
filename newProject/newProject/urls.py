"""
URL configuration for newProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path, re_path, include
from hello.urls import product_patterns, users_patterns


urlpatterns = [
    # http://127.0.0.1:8000
    path('users/', include(users_patterns)),
    path("products/", include(product_patterns))
]




# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', views.index, name='home'),
#     re_path('^about/contact', views.contact, name='contact'),
#     path('about/', views.about, kwargs={"name": "Bob", "age": 30}, name='about'),
#     # re_path(r"^something/\w+/", views.something, name='something'),
# ]

