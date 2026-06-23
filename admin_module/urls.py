from django.urls import path
from . import views

urlpatterns = [
    path('', views.admin_login, name='admin_login'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('add_user/', views.add_user, name='add_user'),
    path('users/', views.user_list, name='user_list'),
    path('edit_user/<int:id>/', views.edit_user, name='edit_user'),
    path('delete_user/<int:id>/', views.delete_user, name='delete_user'),
    path('company_register/', views.company_register, name='company_register'),
    path('company_login/', views.company_login, name='company_login'),
    path('post_job/', views.post_job, name='post_job'),
    path('jobs/', views.job_list, name='job_list'),
    path('apply_job/', views.apply_job, name='apply_job'),
    path('view_applications/', views.view_applications, name='view_applications'),
    path('my_applications/<int:user_id>/', views.my_applications, name='my_applications'),
    path('view_applicants/', views.view_applicants, name='view_applicants'),
    path('search_jobs/', views.search_jobs, name='search_jobs'),
    path('edit_job/<int:job_id>/', views.edit_job, name='edit_job'),
    path('delete_job/<int:job_id>/', views.delete_job, name='delete_job'),
    path('logout/', views.logout_user, name='logout'),
]