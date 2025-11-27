from django.contrib import admin
from django.urls import path, include
from django.conf import settings             # <--- Importe isso
from django.conf.urls.static import static   # <--- Importe isso

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)