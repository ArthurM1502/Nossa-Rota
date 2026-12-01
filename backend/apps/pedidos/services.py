from django.db import transaction
from rest_framework.exceptions import PermissionDenied, ValidationError

from .models import Etapa, HistoricoEtapa, Peca, Pedido


def _ids_da_conexao(conexao):
    alvo = conexao.anuncio or conexao.servico
    dono = getattr(alvo, 'anunciante', None) or alvo.prestador
    return {conexao.interessado_id, dono.id}


@transaction.atomic
def criar_pedido(*, empresa, conexao, titulo, prazo_entrega, pecas, descricao=''):
    if empresa.tipo != 'empresa':
        raise PermissionDenied('Só perfis do tipo empresa criam pedidos.')
    if empresa.id not in _ids_da_conexao(conexao):
        raise ValidationError({'conexao': 'A empresa precisa fazer parte da conexão.'})
    etapa_inicial = Etapa.objects.order_by('ordem').first()
    if etapa_inicial is None:
        raise ValidationError('Nenhuma etapa cadastrada. Carregue a fixture de etapas.')

    pedido = Pedido.objects.create(
        conexao=conexao,
        empresa=empresa,
        responsavel_atual=empresa,
        etapa_atual=etapa_inicial,
        titulo=titulo,
        descricao=descricao,
        prazo_entrega=prazo_entrega,
    )
    Peca.objects.bulk_create([Peca(pedido=pedido, **item) for item in pecas])
    HistoricoEtapa.objects.create(
        pedido=pedido,
        etapa_destino=etapa_inicial,
        movido_por=empresa,
        responsavel=empresa,
        observacao='Pedido criado.',
    )
    return pedido


@transaction.atomic
def movimentar_pedido(*, pedido, movido_por, etapa_destino, responsavel=None, observacao=''):
    if movido_por.id != pedido.responsavel_atual_id:
        raise PermissionDenied('Só o responsável atual pode movimentar este pedido.')
    ultima = Etapa.objects.order_by('-ordem').first()
    if pedido.etapa_atual_id == ultima.id:
        raise ValidationError('Um pedido concluído não pode mais ser movimentado.')

    novo_responsavel = responsavel or pedido.responsavel_atual
    if (
        etapa_destino.id == pedido.etapa_atual_id
        and novo_responsavel.id == pedido.responsavel_atual_id
    ):
        raise ValidationError('Nada a alterar: informe outra etapa ou outro responsável.')

    etapa_origem = pedido.etapa_atual
    pedido.etapa_atual = etapa_destino
    pedido.responsavel_atual = novo_responsavel
    pedido.save(update_fields=['etapa_atual', 'responsavel_atual'])

    return HistoricoEtapa.objects.create(
        pedido=pedido,
        etapa_origem=etapa_origem,
        etapa_destino=etapa_destino,
        movido_por=movido_por,
        responsavel=novo_responsavel,
        observacao=observacao,
    )