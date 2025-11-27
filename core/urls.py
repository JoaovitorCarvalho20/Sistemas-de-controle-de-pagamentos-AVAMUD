
from django.urls import path, include
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.lista_associados, name='lista_associados'),
    path('associado/<int:user_id>/', views.detalhe_associado, name='detalhe_associado'),
    path('associado/<int:user_id>/declaracao/', views.declaracao_regularidade, name='declaracao_regularidade'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]



