from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('insert/', views.insert, name='insert'), 
    path('update/<int:student_id>/', views.updatedata, name='updatedata'),
    path('delete/<int:student_id>/', views.delete, name='delete'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
]