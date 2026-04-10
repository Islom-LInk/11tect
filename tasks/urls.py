from rest_framework.routers import DefaultRouter
from .views import TaskView

router = DefaultRouter()
router.register("", TaskView, basename="tasks")

urlpatterns = router.urls