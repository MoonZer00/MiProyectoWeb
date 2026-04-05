from django.contrib import admin
from django.urls import path
from cuentas import views
from django.contrib.auth import views as auth_views # <-- Importamos las vistas de autenticación

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.pagina_inicio, name='inicio'),
    path('registro/', views.registro, name='registro'),
    # Esta línea activa tu login personalizado:
    path('login/', auth_views.LoginView.as_view(template_name='cuentas/login.html'), name='login'),
    # Y ya que estamos, activemos el logout:
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]