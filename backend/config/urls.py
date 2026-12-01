"""
URL configuration for Nossa_rota project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('apps.catalogo.urls')),
    path('api/contas/', include('apps.contas.urls')),
    path('api/', include('apps.ofertas.urls')),
    path('api/', include('apps.conexoes.urls')),
    path('api/', include('apps.pedidos.urls')),
]

# Só em desenvolvimento (DEBUG=True): o Django entrega as telas do Front-end.
# Em produção, um servidor web deve entregar a pasta frontend/.
if settings.DEBUG:
    urlpatterns += [
        path('', serve, {'path': 'index.html', 'document_root': settings.FRONTEND_DIR}),
        re_path(
            r'^(?P<path>.+\.(?:html|css|js|png|jpg|svg|ttf))$',
            serve,
            {'document_root': settings.FRONTEND_DIR},
        ),
    ]
