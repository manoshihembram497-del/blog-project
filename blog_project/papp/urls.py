from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name = 'index'),
    path('register/', views.register, name = 'register'),
    path('login/', views.login, name= 'login'),
    path('logout/', views.logout, name = 'logout'),
    path('create_post/', views.create_post, name = 'create_post'),
    path('post/<str:pk>/', views.post, name = 'post'),
    path('delete/<str:pk>/', views.delete, name='delete'),
    path('edit_post/<str:pk>/', views.edit_post, name='edit_post'),
    path('comment/<str:pk>', views.comment, name='comment')
]