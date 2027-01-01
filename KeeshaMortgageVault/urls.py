from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('public.urls')),
    path('accounts/', include('accounts.urls')),
    path('mortgages/', include('mortgages.urls')),
    path('consultations/', include('consultations.urls')),
    path('documents/', include('documents.urls')),
    path('enquiries/', include('enquiries.urls')),
    path('dashboard/', include('dashboard.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
