from rest_framework.routers import DefaultRouter

from .api import DynamicFormViewSet, EmployeeViewSet

router = DefaultRouter()
router.register(r"forms", DynamicFormViewSet, basename="dynamic-form")
router.register(r"employees", EmployeeViewSet, basename="employee")

urlpatterns = router.urls

