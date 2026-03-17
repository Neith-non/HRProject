from django.urls import path
from . import views

urlpatterns = [
    # Dept
    path('dept/', views.DeptListView.as_view(), name='dept-list'),
    path('dept/<int:pk>/', views.DeptDetailView.as_view(), name='dept-detail'),
    path('dept/new/', views.DeptCreateView.as_view(), name='dept-create'),
    path('dept/<int:pk>/update/', views.DeptUpdateView.as_view(), name='dept-update'),
    path('dept/<int:pk>/delete/', views.DeptDeleteView.as_view(), name='dept-delete'),

    # Emp
    path('', views.emp_list, name='emp_list'),
    path('emp/', views.EmpListView.as_view(), name='emp-list'),
    path('emp/<int:pk>/', views.EmpDetailView.as_view(), name='emp-detail'),
    path('emp/new/', views.EmpCreateView.as_view(), name='emp-create'),
    path('emp/<int:pk>/update/', views.EmpUpdateView.as_view(), name='emp-update'),
    path('emp/<int:pk>/delete/', views.EmpDeleteView.as_view(), name='emp-delete'),

    # Proj
    path('proj/', views.ProjListView.as_view(), name='proj-list'),
    path('proj/<int:pk>/', views.ProjDetailView.as_view(), name='proj-detail'),
    path('proj/new/', views.ProjCreateView.as_view(), name='proj-create'),
    path('proj/<int:pk>/delete/', views.ProjDeleteView.as_view(), name='proj-delete'),
    path('proj/<int:pk>/update/', views.ProjUpdateView.as_view(), name='proj-update'),

    #Ass
    path('ass/', views.ProjAssListView.as_view(), name='projass-list'),
    path('ass/<int:pk>/', views.ProjAssDetailView.as_view(), name='projass-detail'),
    path('ass/new/', views.ProjAssCreateView.as_view(), name='projass-create'),
    path('ass/<int:pk>/delete/', views.ProjAssDeleteView.as_view(), name='projass-delete'),
    path('ass/<int:pk>/update/', views.ProjAssUpdateView.as_view(), name='projass-update'),
]