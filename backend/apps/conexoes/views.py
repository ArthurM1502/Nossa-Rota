from django.db.models import Q
from rest_framework import mixins, permissions, viewsets
from common.permissions import perfil_do_usuario
from .models import Conexao
from .serializers import ConexaoSerializer


class ConexaoViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    viewsets.GenericViewSet,
):
    serializer_class = ConexaoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        perfil = perfil_do_usuario(self.request.user)
        if not perfil:
            return Conexao.objects.none()

        return (
            Conexao.objects.select_related(
                'interessado',
                'anuncio',
                'anuncio__anunciante',
                'servico',
                'servico__prestador',
            )
            .filter(
                Q(interessado=perfil)
                | Q(anuncio__anunciante=perfil)
                | Q(servico__prestador=perfil)
            )
            .distinct()
        )