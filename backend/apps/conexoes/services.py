from rest_framework.exceptions import ValidationError
from .models import Conexao


def criar_conexao(*, interessado, anuncio=None, servico=None, mensagem=''):
    if bool(anuncio) == bool(servico):
        raise ValidationError('Informe exatamente um alvo: anúncio ou serviço.')

    dono = anuncio.anunciante if anuncio else servico.prestador
    if dono.id == interessado.id:
        raise ValidationError('Você não pode iniciar uma conexão com a sua própria publicação.')

    return Conexao.objects.create(
        interessado=interessado,
        anuncio=anuncio,
        servico=servico,
        mensagem=mensagem,
    )