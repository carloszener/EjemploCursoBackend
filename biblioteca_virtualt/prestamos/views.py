# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# from .models import Prestamo
# from usuarios.models import Usuario
# from libros.models import Libro
# from django.utils import timezone

# class PrestamoApiView(APIView):

#     def get(self, request):
#         prestamos = Prestamo.objects.all()
#         data = [
#             {
#                 "id": p.id,
#                 "id_usuario": p.id_usuario_id,
#                 "id_libro": p.id_libro_id,
#                 "fecha_prestamo": p.fecha_prestamo,
#                 "fecha_devolucion": p.fecha_devolucion,
#             }
#             for p in prestamos
#         ]
#         return Response(data)

#     def post(self, request):
#         usuario = Usuario.objects.get(id=request.data.get("id_usuario"))
#         libro = Libro.objects.get(id=request.data.get("id_libro"))
#         prestamo = Prestamo.objects.create(
#             id_usuario=usuario,
#             id_libro=libro,
#             fecha_prestamo=timezone.now().date()
#         )
#         return Response(
#             {
#                 "id": prestamo.id,
#                 "id_usuario": prestamo.id_usuario_id,
#                 "id_libro": prestamo.id_libro_id,
#                 "fecha_prestamo": prestamo.fecha_prestamo,
#             },
#             status=status.HTTP_201_CREATED,
#         )

from rest_framework import viewsets
from .models import Prestamo
from .serializers import PrestamoSerializer
from rest_framework.permissions import IsAuthenticated
class PrestamoViewSet(viewsets.ModelViewSet):
    queryset = Prestamo.objects.all()
    serializer_class = PrestamoSerializer
    permission_classes = [IsAuthenticated]