from django.db import transaction
from rest_framework.exceptions import PermissionDenied, ValidationError
from .models import Etapa, HistoricoEtapa, Peca, Pedido


@transaction.atomic
def criar_pedido(*, empresa, conexao, titulo, prazo_entrega, pecas, descricao='', responsavel_atual=None, etapa_inicial=None):
    if empresa.tipo != 'empresa':
        raise PermissionDenied('Apenas perfis do tipo empresa podem criar pedidos.')

    if not pecas:
        raise ValidationError({'pecas': 'O pedido precisa conter pelo menos uma peça.'})

    if etapa_inicial is None:
        etapa_inicial = Etapa.objects.order_by('ordem').first()
        if etapa_inicial is None:
            raise ValidationError('Nenhuma etapa cadastrada no sistema.')

    if responsavel_atual is None:
        # Assume a outra ponta da conexão como responsável inicial, ou a própria empresa
        dono_oferta = conexao.anuncio.anunciante if conexao.anuncio else conexao.servico.prestador
        responsavel_atual = dono_oferta if dono_oferta.id != empresa.id else conexao.interessado

    pedido = Pedido.objects.create(
        conexao=conexao,
        empresa=empresa,
        responsavel_atual=responsavel_atual,
        etapa_atual=etapa_inicial,
        titulo=titulo,
        descricao=descricao,
        prazo_entrega=prazo_entrega,
    )

    Peca.objects.bulk_create([
        Peca(pedido=pedido, descricao=item['descricao'], quantidade=item['quantidade'])
        for item in pecas
    ])

    HistoricoEtapa.objects.create(
        pedido=pedido,
        etapa_origem=None,
        etapa_destino=etapa_inicial,
        movido_por=empresa,
        responsavel=responsavel_atual,
        observacao='Pedido criado.',
    )

    return pedido


@transaction.atomic
def movimentar_pedido(*, pedido, movido_por, etapa_destino, responsavel=None, observacao=''):
    if movido_por.id not in {pedido.empresa_id, pedido.responsavel_atual_id}:
        raise PermissionDenied('Apenas a empresa organizadora ou o responsável atual pode movimentar este pedido.')

    etapa_origem = pedido.etapa_atual
    novo_responsavel = responsavel or pedido.responsavel_atual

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