from rest_framework.routers import DefaultRouter

from apps.api.viewsets import TaskViewset

router = DefaultRouter()

router.register(prefix="tasks", viewset=TaskViewset, basename='task')

urlpatterns = router.urls