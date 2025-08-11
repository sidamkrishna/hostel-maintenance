from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('complaints/', views.complaint_list, name='complaint_list'),
    path('admin-panel/', views.admin_panel, name='admin_panel'),
    path('complaint/add/', views.create_complaint, name='create_complaint'),
    path('complaint/<int:pk>/', views.complaint_detail, name='complaint_detail'),
    path('complaint/<int:pk>/update/', views.update_complaint, name='update_complaint'),
    path('complaint/<int:pk>/delete/', views.delete_complaint, name='delete_complaint'), 
]
