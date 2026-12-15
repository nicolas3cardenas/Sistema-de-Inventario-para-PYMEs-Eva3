"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from rest_framework import permissions
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from django.contrib import admin
from django.urls import path,include
from django.contrib.auth import views as auth_views
from biblio_app import views

# Documentación automática de la API (Swagger y ReDoc) con drf-yasg
vista_esquema = get_schema_view(
    openapi.Info(
        title='Documentación API StockPYME',
        default_version='v1.0.0',
        description='Descripción general de los endpoints disponibles en StockPYME, '
                    'sistema de inventario para PYMEs: productos, inventario, movimientos, '
                    'proveedores, clientes, usuarios y auditoría. '
                    'Para probar las operaciones desde Swagger, inicie sesión primero en /login/.',
        contact=openapi.Contact(name='Nicolás Cárdenas Neculhueque')
    ),
    public=True,
    # La documentación es pública; las operaciones de la API siguen exigiendo sesión y permisos
    permission_classes=[permissions.AllowAny]
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.inicio,name='inicio'),
    path('biblio_app/', include('biblio_app.urls')),

    # URL's de autenticación
    path('accounts/', include('django.contrib.auth.urls')),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # URL's de documentación de la API
    path('swagger/', vista_esquema.with_ui('swagger'), name='swagger'),
    path('redoc/', vista_esquema.with_ui('redoc'), name='redoc'),
]
