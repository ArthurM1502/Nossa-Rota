from django.contrib.auth import get_user_model, password_validation
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction

from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from .models import Perfil

from common.validator import somente_digitos, validar_cnpj, validar_telefone


Usuario = get_user_model()


class PerfilSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source='usuario.email', read_only=True)
    nome = serializers.CharField(source='usuario.first_name', read_only=True)

    class Meta:
        model = Perfil
        fields = [
            'id', 
            'nome_exibicao',
            'tipo',
            'cidade',
            'telefone',
            'cnpj',
            'email',
            'nome',
        ]
        read_only_fields = ['id', 'tipo']

    def to_internal_value(self, data):
        data = data.copy()
        for campo in ('cnpj', 'telefone'):
            if campo in data:
                data[campo] = somente_digitos(str(data[campo]))
        return super().to_internal_value(data)

    def validate_cnpj(self, valor):
        return validar_cnpj(valor)

    def validate_telefone(self, valor):
        return validar_telefone(valor)


class PerfilCadastroSerializer(PerfilSerializer):
        class Meta(PerfilSerializer.Meta):
            read_only_fields = ['id']


class CadastroSerializer(serializers.ModelSerializer):
    perfil = PerfilCadastroSerializer()
    password = serializers.CharField(
        write_only=True,
        trim_whitespace=False,
    )
    # Opcional: se for enviada, precisa ser igual à senha.
    confirmar_senha = serializers.CharField(
        write_only=True,
        required=False,
        trim_whitespace=False,
    )
    # O e-mail é obrigatório e é o que a pessoa usa para entrar.
    email = serializers.EmailField()
    nome = serializers.CharField(
        source='first_name',
        required=False,
        allow_blank=True,
        max_length=150,
    )

    class Meta:
        model = Usuario
        fields = [
            'id',
            'username',
            'email',
            'nome',
            'password',
            'confirmar_senha',
            'perfil',
        ]
        read_only_fields = ['id']
        # Se o username não for enviado, usamos o e-mail.
        extra_kwargs = {'username': {'required': False}}

    def validate_email(self, valor):
        valor = valor.strip().lower()
        if Usuario.objects.filter(email__iexact=valor).exists():
            raise serializers.ValidationError('Já existe uma conta com este e-mail.')
        return valor

    def validate(self, attrs):
        if 'confirmar_senha' in attrs and attrs['password'] != attrs['confirmar_senha']:
            raise serializers.ValidationError({
                'confirmar_senha': 'As senhas informadas não coincidem.'
            })

        if not attrs.get('username'):
            username = attrs['email']
            if len(username) > 150 or Usuario.objects.filter(username__iexact=username).exists():
                raise serializers.ValidationError({
                    'email': 'Não foi possível usar este e-mail. Tente outro.'
                })
            attrs['username'] = username

        usuario = Usuario(
            username=attrs.get('username', ''),
            email=attrs.get('email', ''),
        )

        try:
            password_validation.validate_password(
                attrs['password'],
                user=usuario,
            )
        except DjangoValidationError as exc:
            raise serializers.ValidationError({
                'password': list(exc.messages)
            })

        return attrs


    @transaction.atomic
    def create(self, validate_data):
        dados_perfil = validate_data.pop('perfil')
        senha = validate_data.pop('password')
        validate_data.pop('confirmar_senha', None)

        usuario = Usuario.objects.create_user(
            password=senha,
            **validate_data,
        )

        Perfil.objects.create(
            usuario=usuario,
            **dados_perfil,
        )

        return usuario


class LoginEmailSerializer(TokenObtainPairSerializer):
    """Login com e-mail e senha (o login com username continua funcionando)."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['email'] = serializers.EmailField(required=False, write_only=True)
        self.fields['username'].required = False

    def validate(self, attrs):
        email = (attrs.get('email') or '').strip()
        if email:
            usuario = Usuario.objects.filter(email__iexact=email).first()
            # Se não existir, o erro padrão de "credenciais inválidas" aparece.
            attrs['username'] = usuario.username if usuario else email
        elif not attrs.get('username'):
            raise serializers.ValidationError({'email': 'Informe o e-mail.'})
        return super().validate(attrs)
