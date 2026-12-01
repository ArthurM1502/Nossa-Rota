from django.core.exceptions import ObjectDoesNotExist
from rest_framework import permissions


ANUNCIOS_POR_TIPO = {
    'empresa': {'material'},
    'faccao': {'sobra'},
}


PUBLICAM_SERVICOS = {'faccao'}


def perfil_do_usuario(usuario):
    if not getattr(usuario, 'is_authenticated', False):
        return None
    try:
        return usuario.perfil
    except ObjectDoesNotExist:
        return None


def pode_publicar_anuncio(perfil):
    return perfil is not None and perfil.tipo in ANUNCIOS_POR_TIPO


def pode_publicar_servico(perfil):
    return perfil is not None and perfil.tipo in PUBLICAM_SERVICOS


class PodePublicarAnuncio(permissions.BasePermission):
    message = 'O seu tipo de perfil não pode publicar anúncios.'

    def has_permission(self, request, view):
        if request.method != 'POST':
            return True
        return pode_publicar_anuncio(perfil_do_usuario(request.user))


class PodePublicarServico(permissions.BasePermission):
    message = 'O seu tipo de perfil não pode publicar serviços.'

    def has_permission(self, request, view):
        if request.method != 'POST':
            return True
        return pode_publicar_servico(perfil_do_usuario(request.user))


class DonoOuSomenteLeitura(permissions.BasePermission):
    message = 'Só quem publicou pode alterar ou apagar.'

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        dono_id = getattr(obj, 'anunciante_id', None) or getattr(obj, 'prestador_id', None)
        perfil = perfil_do_usuario(request.user)
        return perfil is not None and dono_id == perfil.id


class SomenteInteressadoApaga(permissions.BasePermission):
    message = 'Só quem abriu a conexão pode apagá-la.'

    def has_object_permission(self, request, view, obj):
        if request.method != 'DELETE':
            return True
        perfil = perfil_do_usuario(request.user)
        return perfil is not None and obj.interessado_id == perfil.id


class PodeCriarPedido(permissions.BasePermission):
    message = 'Só perfis do tipo empresa criam pedidos.'

    def has_permission(self, request, view):
        if getattr(view, 'action', None) != 'create':
            return True
        perfil = perfil_do_usuario(request.user)
        return perfil is not None and perfil.tipo == 'empresa'