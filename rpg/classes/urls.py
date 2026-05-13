from rest_framework.routers import DefaultRouter
from .views import ViewSetClasse

router = DefaultRouter()
router.register('classes', ViewSetClasse)

urlpatterns = router.urls
