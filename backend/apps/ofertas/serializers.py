from rest_framework import serializers

from common.permissions import ANUNCIOS_POR_TIPO, perfil_do_usuario

from .models import Anuncio, Servico


class AnuncioSerializer(serializers.ModelSerializer):
    # Campos só de leitura, para as telas não precisarem de várias consultas.
    anunciante_nome = serializers.CharField(source='anunciante.nome_exibicao', read_only=True)
    cidade_nome = serializers.CharField(source='anunciante.cidade.nome', read_only=True)
    cidade_uf = serializers.CharField(source='anunciante.cidade.uf', read_only=True)
    categoria_nome = serializers.CharField(source='categoria.nome', read_only=True)
    tipo = serializers.CharField(source='categoria.tipo', read_only=True)
    unidade_sigla = serializers.CharField(source='unidade.sigla', read_only=True)

    class Meta:
        model = Anuncio
        fields = [
            'id',
            'anunciante',
            'categoria',
            'unidade',
            'titulo',
            'descricao',
            'preco',
            'quantidade_minima',
            'quantidade_disponivel',
            'modalidades_entrega',
            'prazo_entrega_dias',
            'ativo',
            'criado_em',
            'anunciante_nome',
            'cidade_nome',
            'cidade_uf',
            'categoria_nome',
            'tipo',
            'unidade_sigla',
        ]
        read_only_fields = ['id', 'anunciante', 'criado_em']
        extra_kwargs = {
            'preco': {'min_value': 0},
            'quantidade_minima': {'min_value': 0},
            'quantidade_disponivel': {'min_value': 0},
        }

    def validate_categoria(self, categoria):
        perfil = perfil_do_usuario(self.context['request'].user)
        permitidos = ANUNCIOS_POR_TIPO.get(getattr(perfil, 'tipo', None), set())
        if categoria.tipo not in permitidos:
            raise serializers.ValidationError(
                'O seu tipo de perfil não pode publicar anúncios desta categoria.'
            )
        return categoria


class ServicoSerializer(serializers.ModelSerializer):
    prestador_nome = serializers.CharField(source='prestador.nome_exibicao', read_only=True)
    cidade_nome = serializers.CharField(source='prestador.cidade.nome', read_only=True)
    cidade_uf = serializers.CharField(source='prestador.cidade.uf', read_only=True)
    categoria_nome = serializers.CharField(source='categoria.nome', read_only=True)

    class Meta:
        model = Servico
        fields = [
            'id',
            'prestador',
            'categoria',
            'descricao',
            'preco',
            'ativo',
            'criado_em',
            'prestador_nome',
            'cidade_nome',
            'cidade_uf',
            'categoria_nome',
        ]
        read_only_fields = ['id', 'prestador', 'criado_em']
        extra_kwargs = {'preco': {'min_value': 0}}