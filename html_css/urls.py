from django.contrib import admin
from django.urls import path
from myapp.views import uy,about,homepage

from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',uy),
    path('about/',about,name='misali'),
    path('',homepage,name='home')
]
urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)