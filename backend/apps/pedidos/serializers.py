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


class HistoricoEtapaSerializer(serializers.ModelSerializer):
    etapa_origem_nome = serializers.CharField(source='etapa_origem.nome', read_only=True, default=None)
    etapa_destino_nome = serializers.CharField(source='etapa_destino.nome', read_only=True)
    movido_por_nome = serializers.CharField(source='movido_por.nome_exibicao', read_only=True)
    responsavel_nome = serializers.CharField(source='responsavel.nome_exibicao', read_only=True)

    class Meta:
        model = HistoricoEtapa
        fields = [
            'id',
            'etapa_origem',
            'etapa_origem_nome',
            'etapa_destino',
            'etapa_destino_nome',
            'movido_por',
            'movido_por_nome',
            'responsavel',
            'responsavel_nome',
            'observacao',
            'em',
        ]


class PedidoSerializer(serializers.ModelSerializer):
    pecas = PecaSerializer(many=True)
    historico = HistoricoEtapaSerializer(many=True, read_only=True)
    empresa_nome = serializers.CharField(source='empresa.nome_exibicao', read_only=True)
    responsavel_atual_nome = serializers.CharField(source='responsavel_atual.nome_exibicao', read_only=True)
    etapa_atual_nome = serializers.CharField(source='etapa_atual.nome', read_only=True)

    class Meta:
        model = Pedido
        fields = [
            'id',
            'conexao',
            'empresa',
            'empresa_nome',
            'responsavel_atual',
            'responsavel_atual_nome',
            'etapa_atual',
            'etapa_atual_nome',
            'titulo',
            'descricao',
            'prazo_entrega',
            'criado_em',
            'pecas',
            'historico',
        ]
        read_only_fields = ['id', 'empresa', 'criado_em']
        extra_kwargs = {
            'responsavel_atual': {'required': False},
            'etapa_atual': {'required': False},
        }

    def create(self, validated_data):
        pecas_data = validated_data.pop('pecas')
        etapa_inicial = validated_data.pop('etapa_atual', None)
        empresa = self.context['request'].user.perfil
        return criar_pedido(
            empresa=empresa,
            pecas=pecas_data,
            etapa_inicial=etapa_inicial,
            **validated_data,
        )


class MovimentarPedidoSerializer(serializers.Serializer):
    etapa_destino = serializers.PrimaryKeyRelatedField(queryset=Etapa.objects.all())
    responsavel = serializers.PrimaryKeyRelatedField(
        queryset=Perfil.objects.all(),
        required=False,
        allow_null=True,
    )
    observacao = serializers.CharField(required=False, allow_blank=True, default='')