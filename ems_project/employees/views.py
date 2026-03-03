import json
from typing import Any, Dict, List

from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET, require_POST

from .models import DynamicForm, DynamicField, Employee


def _get_default_form(request: HttpRequest) -> DynamicForm:
    form, _ = DynamicForm.objects.get_or_create(
        slug="employee-form",
        defaults={"name": "Employee Details Form", "created_by": request.user if request.user.is_authenticated else None},
    )
    return form


@login_required
def form_builder_view(request: HttpRequest) -> HttpResponse:
    dynamic_form = _get_default_form(request)

    if request.method == "POST":
        DynamicField.objects.filter(form=dynamic_form).delete()
        labels: List[str] = request.POST.getlist("label[]")
        types: List[str] = request.POST.getlist("type[]")
        for idx, (label, field_type) in enumerate(zip(labels, types)):
            if label.strip():
                DynamicField.objects.create(
                    form=dynamic_form,
                    label=label.strip(),
                    field_type=field_type,
                    order=idx,
                )
        return redirect("employees:form_builder")

    fields = dynamic_form.fields.all()
    return render(
        request,
        "employees/form_builder.html",
        {"form_def": dynamic_form, "fields": fields},
    )


@login_required
def employee_form_page(request: HttpRequest) -> HttpResponse:
    dynamic_form = _get_default_form(request)
    fields = dynamic_form.fields.all()
    return render(
        request,
        "employees/employee_form.html",
        {"form_def": dynamic_form, "fields": fields},
    )


@login_required
def employee_edit_page(request: HttpRequest, pk: int) -> HttpResponse:
    dynamic_form = _get_default_form(request)
    employee = get_object_or_404(Employee, pk=pk, form=dynamic_form)
    fields = dynamic_form.fields.all()
    return render(
        request,
        "employees/employee_edit.html",
        {"form_def": dynamic_form, "fields": fields, "employee": employee},
    )


@login_required
@require_POST
def employee_create_api(request: HttpRequest) -> JsonResponse:
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON payload"}, status=400)

    form = _get_default_form(request)
    data: Dict[str, Any] = payload.get("data", {})

    Employee.objects.create(form=form, data=data)
    return JsonResponse({"success": True})


@login_required
@require_POST
def employee_update_api(request: HttpRequest, pk: int) -> JsonResponse:
    employee = get_object_or_404(Employee, pk=pk)
    try:
        payload = json.loads(request.body.decode("utf-8"))
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON payload"}, status=400)

    data: Dict[str, Any] = payload.get("data", {})
    employee.data = data
    employee.save()
    return JsonResponse({"success": True})


@login_required
@require_POST
def employee_delete_api(request: HttpRequest, pk: int) -> JsonResponse:
    employee = get_object_or_404(Employee, pk=pk)
    employee.delete()
    return JsonResponse({"success": True})


@login_required
@require_GET
def employee_list_view(request: HttpRequest) -> HttpResponse:
    form_def = _get_default_form(request)
    employees_qs = Employee.objects.filter(form=form_def).order_by("-created_at")
    fields = list(form_def.fields.all())

    # Simple in-Python filtering based on dynamic labels
    filters: Dict[str, str] = {}
    for field in fields:
        value = request.GET.get(field.label)
        if value:
            filters[field.label] = value

    employees: List[Employee] = []
    for emp in employees_qs:
        matches = True
        for label, value in filters.items():
            if str(emp.data.get(label, "")).lower() != value.lower():
                matches = False
                break
        if matches:
            employees.append(emp)

    context = {
        "form_def": form_def,
        "fields": fields,
        "employees": employees,
        "filters": filters,
    }
    return render(request, "employees/employee_list.html", context)

