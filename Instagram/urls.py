
from django.contrib import admin
from django.urls import path,include
from django.views.generic.base import TemplateView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('messenger.urls')),
    #path('', TemplateView.as_view(template_name='index.html'), name='home')
] 

admin.site.site_header = "Instagram lite"
admin.site.site_title = "Instagram Admin Portal"
admin.site.index_title = "Welcome to Instagram Portal"