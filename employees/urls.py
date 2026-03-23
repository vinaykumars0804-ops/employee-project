from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('home/', views.home, name='home'),
    path('add/', views.add_employee, name='add'),
    path('edit/<int:id>/', views.edit_employee, name='edit'),
    path('delete/<int:id>/', views.delete_employee, name='delete'),
    path('logout/', views.logout_view, name='logout'),
]