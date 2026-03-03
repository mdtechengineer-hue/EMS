from django.conf import settings
from django.db import models


class DynamicForm(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name


class DynamicField(models.Model):
    TEXT = "text"
    NUMBER = "number"
    DATE = "date"
    PASSWORD = "password"

    FIELD_TYPES = [
        (TEXT, "Text"),
        (NUMBER, "Number"),
        (DATE, "Date"),
        (PASSWORD, "Password"),
    ]

    form = models.ForeignKey(
        DynamicForm, on_delete=models.CASCADE, related_name="fields"
    )
    label = models.CharField(max_length=150)
    field_type = models.CharField(max_length=20, choices=FIELD_TYPES)
    required = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return f"{self.label} ({self.field_type})"


class Employee(models.Model):
    form = models.ForeignKey(DynamicForm, on_delete=models.PROTECT, related_name="employees")
    data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        display = self.data.get("Name") or self.data.get("Full Name")
        return display or f"Employee {self.pk}"

