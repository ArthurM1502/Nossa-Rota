from rest_framework import serializers
from .models import Conexao
from .services import criar_conexao


class ConexaoSerializer(serializers.ModelSerializer):
    interessado_nome = serializers.CharField(source='interessado.nome_exibicao', read_only=True)
    alvo_titulo = serializers.SerializerMethodField()
    alvo_tipo = serializers.SerializerMethodField()
    destinatario_id = serializers.SerializerMethodField()
    destinatario_nome = serializers.SerializerMethodField()

    class Meta:
        model = Conexao
        fields = [
            'id',
            'interessado',
            'interessado_nome',
            'destinatario_id',
            'destinatario_nome',
            'anuncio',
            'servico',
            'alvo_tipo',
            'alvo_titulo',
            'mensagem',
            'criado_em',
        ]
        read_only_fields = ['id', 'interessado', 'criado_em']

    def get_alvo_tipo(self, obj):
        return 'anuncio' if obj.anuncio_id else 'servico'

    def get_alvo_titulo(self, obj):
        alvo = obj.anuncio or obj.servico
        return str(alvo) if alvo else None

    def get_destinatario_id(self, obj):
        dono = obj.anuncio.anunciante if obj.anuncio else obj.servico.prestador
        return dono.id

    def get_destinatario_nome(self, obj):
        dono = obj.anuncio.anunciante if obj.anuncio else obj.servico.prestador
        return dono.nome_exibicao

    def validate(self, attrs):
        anuncio = attrs.get('anuncio')
        servico = attrs.get('servico')
        if bool(anuncio) == bool(servico):
            raise serializers.ValidationError('Informe exatamente um alvo: anúncio ou serviço.')
        return attrs

    def create(self, validated_data):
        perfil = self.context['request'].user.perfil
        return criar_conexao(interessado=perfil, **validated_data)