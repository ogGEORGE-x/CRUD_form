"""
URL configuration for crudpro project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('crudx.urls')),
    path('edit/', include('crudx.urls')),
    path('update/', include('crudx.urls')),
    path('delete/', include('crudx.urls')), 
    path('show/', include('crudx.urls')),
    path('add/', include('crudx.urls')),
    path('show/add/', include('crudx.urls')),
    path('show/edit/', include('crudx.urls')),
    path('show/update/', include('crudx.urls')),
    path('show/delete/', include('crudx.urls')),
    path('add/show/', include('crudx.urls')),
    path('add/edit/', include('crudx.urls')),
    path('add/update/', include('crudx.urls')),
    path('add/delete/', include('crudx.urls')),
    path('edit/show/', include('crudx.urls')),
    path('edit/add/', include('crudx.urls')),
    path('edit/update/', include('crudx.urls')),
    path('edit/delete/', include('crudx.urls')),
    path('update/show/', include('crudx.urls')),
    path('update/add/', include('crudx.urls')), 

]
