import re

from rest_framework import serializers


def somente_digitos(valor):
    return re.sub(r'\D', '', valor or '')


def validar_cnpj(valor):
    if valor and len(valor) != 14:
        raise serializers.ValidationError('O CNPJ deve ter 14 dígitos.')
    return valor


def validar_telefone(valor):
    if len(valor) not in (10, 11):
        raise serializers.ValidationError('Informe o telefone com DDD, com 10 ou 11 dígitos.')
    return valor