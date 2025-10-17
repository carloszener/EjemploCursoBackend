# from django.urls import path
# from .views import PrestamoApiView

# urlpatterns = [
#     path('prestamos/', PrestamoApiView.as_view()),
# ]

from rest_framework.routers import DefaultRouter
from .views import PrestamoViewSet

router = DefaultRouter()
router.register(r'prestamos', PrestamoViewSet, basename='prestamo')

urlpatterns = router.urls