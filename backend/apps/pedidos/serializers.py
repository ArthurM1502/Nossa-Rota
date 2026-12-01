from datetime import date

from rest_framework import serializers

from apps.contas.models import Perfil

from .models import Etapa, HistoricoEtapa, Peca, Pedido
from .services import criar_pedido


class EtapaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etapa
        fields = ['id', 'nome', 'ordem']


class PecaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Peca
        fields = ['id', 'descricao', 'quantidade']
        extra_kwargs = {'quantidade': {'min_value': 1}}


class HistoricoEtapaSerializer(serializers.ModelSerializer):
    etapa_origem_nome = serializers.CharField(
        source='etapa_origem.nome', read_only=True, default=None
    )
    etapa_destino_nome = serializers.CharField(source='etapa_destino.nome', read_only=True)
    movido_por_nome = serializers.CharField(source='movido_por.nome_exibicao', read_only=True)
    responsavel_nome = serializers.CharField(source='responsavel.nome_exibicao', read_only=True)

    class Meta:
        model = HistoricoEtapa
        fields = [
            'id', 'etapa_origem', 'etapa_origem_nome', 'etapa_destino',
            'etapa_destino_nome', 'movido_por', 'movido_por_nome',
            'responsavel', 'responsavel_nome', 'observacao', 'em',
        ]


class PedidoSerializer(serializers.ModelSerializer):
    pecas = PecaSerializer(many=True, read_only=True)
    historico = HistoricoEtapaSerializer(many=True, read_only=True)
    empresa_nome = serializers.CharField(source='empresa.nome_exibicao', read_only=True)
    responsavel_atual_nome = serializers.CharField(
        source='responsavel_atual.nome_exibicao', read_only=True
    )
    etapa_atual_nome = serializers.CharField(source='etapa_atual.nome', read_only=True)

    class Meta:
        model = Pedido
        fields = [
            'id', 'conexao', 'empresa', 'empresa_nome', 'responsavel_atual',
            'responsavel_atual_nome', 'etapa_atual', 'etapa_atual_nome',
            'titulo', 'descricao', 'prazo_entrega', 'criado_em',
            'pecas', 'historico',
        ]
        read_only_fields = fields


class PedidoCriarSerializer(serializers.ModelSerializer):
    pecas = PecaSerializer(many=True, allow_empty=False)

    class Meta:
        model = Pedido
        fields = ['conexao', 'titulo', 'descricao', 'prazo_entrega', 'pecas']

    def validate_prazo_entrega(self, valor):
        if valor < date.today():
            raise serializers.ValidationError('O prazo não pode estar no passado.')
        return valor

    def create(self, validated_data):
        return criar_pedido(**validated_data)

    def to_representation(self, instance):
        return PedidoSerializer(instance, context=self.context).data


class MovimentarPedidoSerializer(serializers.Serializer):
    etapa_destino = serializers.PrimaryKeyRelatedField(queryset=Etapa.objects.all())
    responsavel = serializers.PrimaryKeyRelatedField(
        queryset=Perfil.objects.exclude(tipo='comercio'),
        required=False,
    )
    observacao = serializers.CharField(required=False, allow_blank=True, default='')