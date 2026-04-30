from django.urls import path
from . import views

urlpatterns = [
    # 'students' emas, aynan 'list' bo'lishi kerak
    path('', views.student_list, name='list'), 
    path('create/', views.student_create, name='create'),
    path('update/<slug:slug>/', views.student_update, name='update'),
    path('delete/<slug:slug>/', views.student_delete, name='delete'),
]






