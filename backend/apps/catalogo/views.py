from rest_framework import permissions, viewsets

from .models import Categoria, Cidade, ModalidadeEntrega, Unidade
from .serializers import (
    CategoriaSerializer,
    CidadeSerializer, 
    ModalidadeEntregaSerializer, 
    UnidadeSerializer,
)


class CidadeViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.AllowAny]
    queryset = Cidade.objects.all()
    serializer_class = CidadeSerializer


class UnidadeViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.AllowAny]
    queryset = Unidade.objects.all()
    serializer_class = UnidadeSerializer


class ModalidadeEntregaViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.AllowAny]
    queryset = ModalidadeEntrega.objects.all()
    serializer_class = ModalidadeEntregaSerializer


class CategoriaViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.AllowAny]
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer