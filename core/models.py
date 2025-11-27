from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator # <--- Importante para validar espaços

STATUS_CHOICES_PAGAMENTO = [
    ('PENDENTE', 'Pendente'),
    ('PAGO', 'Pago'),
    ('ATRASADO', 'Atrasado'),
]

class Usuario(AbstractUser):
    # Sobrescrevemos o username padrão para aceitar ESPAÇOS
    username = models.CharField(
        max_length=150,
        unique=True,
        validators=[RegexValidator(
            regex=r'^[\w.@+\- ]+$', # <--- Note o espaço adicionado dentro dos colchetes
            message='O nome de usuário pode conter letras, números, espaços e @/./+/-/_',
        )],
        error_messages={
            'unique': "Já existe um usuário com este nome.",
        },
    )

    # Campos extras
    cpf = models.CharField(max_length=14, unique=True, null=True, blank=True)
    cnpj = models.CharField(max_length=18, null=True, blank=True)
    telefone = models.CharField(max_length=20, null=True, blank=True)
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.username})"

    def is_inadimplente(self):
        # Verifica se o usuário tem algum pagamento com status 'ATRASADO'
        return self.pagamentos.filter(status='ATRASADO').exists()

class Endereco(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='enderecos')
    
    rua = models.CharField(max_length=255)
    numero = models.CharField(max_length=20)
    bairro = models.CharField(max_length=100)
    cidade = models.CharField(max_length=100)
    estado = models.CharField(max_length=2)
    cep = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.rua}, {self.numero} - {self.cidade}"

class Pagamento(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='pagamentos')
    
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data_pagamento = models.DateTimeField(null=True, blank=True)
    data_vencimento = models.DateField()
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES_PAGAMENTO, default='PENDENTE')
    
    # Campo para upload do comprovante
    comprovante = models.FileField(upload_to='comprovantes/%Y/%m/', null=True, blank=True)

    def __str__(self):
        return f"R$ {self.valor} - {self.usuario.username} ({self.status})"

class Configuracao(models.Model):
    nome_associacao = models.CharField(max_length=255, default="AVAMUD")
    descricao_associacao = models.CharField(max_length=255, default="Associação dos Vendedores e Ambulantes")
    cnpj_associacao = models.CharField(max_length=18, default="00.000.000/0001-00")
    endereco_associacao = models.CharField(max_length=255, default="Rua Exemplo, 123 - Centro")

    class Meta:
        verbose_name = "Configuração do Sistema"
        verbose_name_plural = "Configurações"

    def __str__(self):
        return "Configurações Gerais"