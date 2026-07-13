from rest_framework.routers import DefaultRouter
from .views import ViewSetCampanha

router = DefaultRouter()
router.register('campanhas', ViewSetCampanha)

urlpatterns = router.urls
