from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup, name='signup'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add_patient/', views.add_patient, name='add_patient'),
    path('patients/', views.patient_list, name='patient_list'),
    path('add_report/', views.add_report, name='add_report'),
    path('add_doctor/', views.add_doctor, name='add_doctor'),
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('reports/', views.report_list, name='report_list'),
    path('view_report/<int:report_id>/', views.view_report, name='view_report'),
    path('logout/', views.logout_user, name='logout'),
]