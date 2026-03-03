from django.urls import path

from . import views

app_name = "employees"

urlpatterns = [
    path("forms/builder/", views.form_builder_view, name="form_builder"),
    path("create/", views.employee_form_page, name="employee_create_page"),
    path("<int:pk>/edit/", views.employee_edit_page, name="employee_edit_page"),
    path("list/", views.employee_list_view, name="employee_list"),
    # AJAX endpoints
    path("api/employees/create/", views.employee_create_api, name="employee_create_api"),
    path("api/employees/<int:pk>/update/", views.employee_update_api, name="employee_update_api"),
    path("api/employees/<int:pk>/delete/", views.employee_delete_api, name="employee_delete_api"),
]

