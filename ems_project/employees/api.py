from rest_framework import serializers, viewsets, permissions

from .models import DynamicForm, DynamicField, Employee


class DynamicFieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = DynamicField
        fields = ["id", "label", "field_type", "required", "order"]


class DynamicFormSerializer(serializers.ModelSerializer):
    fields = DynamicFieldSerializer(many=True)

    class Meta:
        model = DynamicForm
        fields = ["id", "name", "slug", "fields"]

    def create(self, validated_data):
        fields_data = validated_data.pop("fields", [])
        form = DynamicForm.objects.create(**validated_data)
        for index, field_data in enumerate(fields_data):
            DynamicField.objects.create(form=form, order=index, **field_data)
        return form

    def update(self, instance, validated_data):
        fields_data = validated_data.pop("fields", [])
        instance.name = validated_data.get("name", instance.name)
        instance.slug = validated_data.get("slug", instance.slug)
        instance.save()

        instance.fields.all().delete()
        for index, field_data in enumerate(fields_data):
            DynamicField.objects.create(form=instance, order=index, **field_data)
        return instance


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ["id", "form", "data", "created_at", "updated_at"]
        read_only_fields = ["created_at", "updated_at"]


class DynamicFormViewSet(viewsets.ModelViewSet):
    queryset = DynamicForm.objects.all()
    serializer_class = DynamicFormSerializer
    permission_classes = [permissions.IsAuthenticated]


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [permissions.IsAuthenticated]

