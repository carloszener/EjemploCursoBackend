# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# from .models import Usuario

# class UsuarioApiView(APIView):

#     def get(self, request):
#         usuarios = Usuario.objects.all()
#         data = [{"id": u.id, "username": u.username, "email": u.email, "rol": u.rol} for u in usuarios]
#         return Response(data)

#     def post(self, request):
#         nuevo_usuario = Usuario.objects.create(
#             username=request.data.get("username"),
#             email=request.data.get("email"),
#             rol=request.data.get("rol"),
#             ciudad=request.data.get("ciudad"),
#         )
#         nuevo_usuario.set_password(request.data.get("password"))
#         nuevo_usuario.save()
#         return Response({"id": nuevo_usuario.id, "username": nuevo_usuario.username}, status=status.HTTP_201_CREATED)

from rest_framework import viewsets
from .models import Usuario
from .serializers import UsuarioSerializer
from rest_framework.permissions import IsAuthenticated

class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    permission_classes = [IsAuthenticated]