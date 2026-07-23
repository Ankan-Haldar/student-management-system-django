from django.contrib import admin
from django.urls import path, include

from students import views as student_views

urlpatterns = [
    path("admin/", admin.site.urls),

    # Authentication
    path("accounts/", include("accounts.urls")),

    # Dashboard (Home)
    path("", student_views.dashboard, name="dashboard"),

    # Student CRUD
    path("dashboard/", student_views.dashboard, name="dashboard"),
    path("students/", student_views.student_list, name="student_list"),
    path("students/add/", student_views.student_create, name="student_create"),
    path("students/edit/<int:pk>/", student_views.student_update, name="student_update"),
    path("students/delete/<int:pk>/", student_views.student_delete, name="student_delete"),
]