import django_filters as filters
from django.db.models import Q

from common.permissions import perfil_do_usuario

from .models import Conexao


class ConexaoFilter(filters.FilterSet):
    direcao = filters.ChoiceFilter(
        choices=[('enviadas', 'Enviadas'), ('recebidas', 'Recebidas')],
        method='filtrar_direcao',
    )

    class Meta:
        model = Conexao
        fields = []

    def filtrar_direcao(self, queryset, name, valor):
        perfil = perfil_do_usuario(self.request.user)
        if valor == 'enviadas':
            return queryset.filter(interessado=perfil)
        return queryset.filter(Q(anuncio__anunciante=perfil) | Q(servico__prestador=perfil))