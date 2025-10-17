# from django.urls import path
# from .views import UsuarioApiView

# urlpatterns = [
#     path('usuarios/', UsuarioApiView.as_view()),
# ]

from rest_framework.routers import DefaultRouter
from .views import UsuarioViewSet

router = DefaultRouter()
router.register(r'usuarios', UsuarioViewSet, basename='usuario')

urlpatterns = router.urls