"""
URL configuration for webapp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import path
from myapp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('about', views.about),
    path('appointment', views.appointment),
    path('a_show', views.a_show),
    path('a_update/<int:id>', views.a_update),
    path('a_delete/<int:id>', views.a_delete),
    path('blog', views.blog),
    path('contact', views.contact),
    path('c_show', views.c_show),
    path('c_update/<int:id>', views.c_update),
    path('c_delete/<int:id>', views.c_delete),
    path('detail', views.detail),
    path('', views.index),
    path('signup', views.signup),
    path('d_signup', views.d_signup),
    path('login', views.login),
    path('logout', views.logout),
    path('d_index', views.d_index),
    path('d_login', views.d_login),
    path('Newsletter', views.Newsletter),
    path('price', views.price),
    path('prescription', views.prescription),
    path('prescription_show', views.prescription_show),
    path('search', views.search),
    path('service', views.service),
    path('team', views.team),
    path('testimonial', views.testimonial),
]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

