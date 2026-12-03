
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from django.contrib.sitemaps.views import sitemap
from portfolio.sitemaps import StaticViewSitemap


# Sitemap configuration
sitemaps = {
    'static': StaticViewSitemap,
}


urlpatterns = [
    # Admin panel
    path('admin/', admin.site.urls),

    # Portfolio application
    path('', include('portfolio.urls')),

    # Google XML Sitemap
    path(
        'sitemap.xml',
        sitemap,
        {'sitemaps': sitemaps},
        name='django_sitemap',
    ),
]


# Serve uploaded media files during development
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
