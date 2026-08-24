from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("api/colleges/", views.college_list, name="college-list"),
    path("api/colleges/<int:pk>/", views.college_detail, name="college-detail"),
]
