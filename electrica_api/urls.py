"""electrica_api URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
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
from django.urls import path, include
from core import views
from django.conf.urls.static import static
from django.conf import settings

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # --- AUTENTICACIÓN JWT ---
    # Reemplazamos la lógica de views.CreateTokenView (authtoken) por JWT
    path('core/user/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('core/user/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Este era tu endpoint viejo de authtoken, puedes comentarlo o borrarlo
    # path('core/user/token', views.CreateTokenView.as_view(), name='token'),

    # --- USUARIOS ---
    path('core/user/create', views.CreateUserAdminView.as_view(), name='create-adm'),
    path('core/user/update/me', views.ManageUserView.as_view(), name='user'),
    path('core/user/me', views.get_status_client),
    
    # --- FACTURAS ---
    path('core/user/operator/create/bill', views.CreateBill.as_view(), name='CreateBills'),
    path('core/factura/view/<int:pk>/', views.SelectSingleBillView.as_view(), name='verFactura'),
    path('core/factura/view/', views.SelectAllBillView.as_view(), name='verTodasFacturas'),
    path('core/user/operator/client-expired-bills/<int:cid>/', views.get_client_facturas_vencidas, name='expiredBills'),
    path('core/factura/client/view/<int:pk>/', views.get_client_factura),
    path('core/operator/generar_factura/<int:pk>/', views.crear_factura),  

    # --- REPORTES ---
    path('core/reporte/create', views.createReportView.as_view(), name='createReporte'),
    path('core/reporte/view/<int:pk>/', views.SelectSingleReportView.as_view(), name='verReporte'),
    path('core/reporte/view/', views.SelectAllReportView.as_view(), name='verTodosReportes'), 

    # --- ADMINISTRACIÓN DE PERSONAL ---
    path('core/user/staff/client/list', views.admin_list_clients),
    path('core/user/staff/operator/list', views.admin_list_operators),
    path('core/user/staff/manager/list', views.admin_list_managers),
    
    # --- PAGOS Y ESTADOS ---
    path('core/user/client/pay', views.verificarFacturaCliente),
    path('core/user/operator/pay', views.verificarFacturaOperador),
    path('core/user/client/update/<int:pk>/', views.admin_get_put_client),
    path('core/user/operator/update/<int:pk>/', views.admin_get_put_operator),
    path('core/user/manager/update/<int:pk>/', views.admin_get_put_manager),  
    path('core/user/client/consumo/<int:pk>/', views.obtener_consumo_cliente),
    path('core/user/gerente/getrol/<int:pk>/', views.manager_get_rol_user), 
    path('core/user/operator/change_client_status/<int:pk>/', views.operator_change_client_service_status),
    path('core/user/admin/change_user_status/<int:pk>/', views.admin_change_user_status),

    # --- PUBLICIDAD ---
    path('core/user/operator/publicidad', views.operator_register_ads),
    path('core/user/gerente/delete/publicidad/<int:pk>/', views.manager_delete_ad),   
]

# Servir archivos estáticos y media
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
urlpatterns += static(settings.PDF_URL, document_root=settings.PDF_ROOT)