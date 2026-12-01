from rest_framework import serializers

from common.permissions import perfil_do_usuario

from .models import Conexao


class ConexaoSerializer(serializers.ModelSerializer):
    contato = serializers.SerializerMethodField()

    class Meta:
        model = Conexao
        fields = ['id', 'interessado', 'anuncio', 'servico', 'mensagem', 'contato', 'criado_em']
        read_only_fields = ['id', 'interessado', 'criado_em']

    def get_contato(self, conexao):
        """Dados da outra parte da conexão."""
        perfil = perfil_do_usuario(self.context['request'].user)
        alvo = conexao.anuncio or conexao.servico
        dono = getattr(alvo, 'anunciante', None) or alvo.prestador
        outro = conexao.interessado if perfil == dono else dono
        return {'nome_exibicao': outro.nome_exibicao, 'telefone': outro.telefone}

    def validate(self, attrs):
        anuncio = attrs.get('anuncio')
        servico = attrs.get('servico')
        if (anuncio is None) == (servico is None):
            raise serializers.ValidationError('Informe um anúncio ou um serviço, e não os dois.')
        alvo = anuncio or servico
        if not alvo.ativo:
            raise serializers.ValidationError('Este item não está mais disponível.')
        dono = getattr(alvo, 'anunciante', None) or alvo.prestador
        if dono == perfil_do_usuario(self.context['request'].user):
            raise serializers.ValidationError('Você não pode abrir conexão com o seu próprio item.')
        return attrs