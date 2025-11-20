from django.urls import path
from django.contrib.auth.views import LogoutView

from . import views

urlpatterns = [
    # Autenticación
    path('login/', views.Logueo.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('registro/', views.PaginaRegistro.as_view(), name='registro'),

    # Tareas
    path('', views.ListaPendientes.as_view(), name='tareas'),
    path('tarea/<int:pk>/', views.DetalleTarea.as_view(), name='tarea'),
    path('crear-tarea/', views.CrearTarea.as_view(), name='crear-tarea'),
    path('editar-tarea/<int:pk>/', views.EditarTarea.as_view(), name='editar-tarea'),
    path('eliminar-tarea/<int:pk>/', views.EliminarTarea.as_view(), name='eliminar-tarea'),
    path('cambiar-estado/<int:pk>/', views.cambiar_estado_tarea, name='cambiar-estado'),
]


