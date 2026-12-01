import django_filters as filters

from common.permissions import perfil_do_usuario

from .models import Pedido


class PedidoFilter(filters.FilterSet):
    papel = filters.ChoiceFilter(
        choices=[('organizador', 'Organizador'), ('responsavel', 'Responsável')],
        method='filtrar_papel',
    )

    class Meta:
        model = Pedido
        fields = ['etapa_atual']

    def filtrar_papel(self, queryset, name, valor):
        perfil = perfil_do_usuario(self.request.user)
        if valor == 'organizador':
            return queryset.filter(empresa=perfil)
        return queryset.filter(responsavel_atual=perfil)