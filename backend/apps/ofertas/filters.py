import django_filters as filters
from django.db.models import Q

from apps.catalogo.models import Categoria

from .models import Anuncio, Servico


class AnuncioFilter(filters.FilterSet):
    cidade = filters.NumberFilter(field_name='anunciante__cidade')
    tipo = filters.ChoiceFilter(
        field_name='categoria__tipo', choices=Categoria.Tipo.choices
    )
    preco_max = filters.NumberFilter(field_name='preco', lookup_expr='lte')
    minimo_ate = filters.NumberFilter(method='filtrar_minimo')
    entrega = filters.NumberFilter(
        field_name='modalidades_entrega', distinct=True
    )
    busca = filters.CharFilter(method='filtrar_busca')
    ordering = filters.OrderingFilter(fields=('preco', 'criado_em'))

    class Meta:
        model = Anuncio
        fields = ['categoria', 'unidade']

    def filtrar_minimo(self, queryset, name, valor):
        return queryset.filter(
            Q(quantidade_minima__isnull=True) | Q(quantidade_minima__lte=valor)
        )

    def filtrar_busca(self, queryset, name, valor):
        return queryset.filter(
            Q(titulo__icontains=valor) | Q(descricao__icontains=valor)
        )


class ServicoFilter(filters.FilterSet):
    cidade = filters.NumberFilter(field_name='prestador__cidade')
    preco_max = filters.NumberFilter(field_name='preco', lookup_expr='lte')
    busca = filters.CharFilter(method='filtrar_busca')
    ordering = filters.OrderingFilter(fields=('preco', 'criado_em'))

    class Meta:
        model = Servico
        fields = ['categoria']

    def filtrar_busca(self, queryset, name, valor):
        return queryset.filter(
            Q(descricao__icontains=valor) | Q(categoria__nome__icontains=valor)
        )