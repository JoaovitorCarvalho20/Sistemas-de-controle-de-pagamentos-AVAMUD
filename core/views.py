from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, Q
import datetime
from .models import Usuario, Pagamento, Configuracao

@login_required
def lista_associados(request):
    # 1. Pega todos os associados (exceto admin)
    associados = Usuario.objects.filter(is_superuser=False)
    
    # 2. LÓGICA DE BUSCA (Search Bar)
    termo_busca = request.GET.get('q')
    if termo_busca:
        associados = associados.filter(
            Q(username__icontains=termo_busca) |
            Q(first_name__icontains=termo_busca) |
            Q(last_name__icontains=termo_busca) |
            Q(email__icontains=termo_busca) |
            Q(cpf__icontains=termo_busca)
        )
    
    # 3. CÁLCULOS DO DASHBOARD (Cards Coloridos)
    # Total Recebido (Soma de tudo que é 'PAGO')
    total_recebido = Pagamento.objects.filter(status='PAGO').aggregate(Sum('valor'))['valor__sum'] or 0

    # Total a Receber (Soma de PENDENTE e ATRASADO)
    total_pendente = Pagamento.objects.filter(status__in=['PENDENTE', 'ATRASADO']).aggregate(Sum('valor'))['valor__sum'] or 0
    
    # Quantidade de Inadimplentes (Pessoas com pelo menos 1 conta ATRASADA)
    qtd_inadimplentes = Pagamento.objects.filter(status='ATRASADO').values('usuario').distinct().count()

    # Busca a configuração da associação para o footer e navbar
    configuracao = Configuracao.objects.first()
    if not configuracao:
        configuracao = Configuracao.objects.create() # Cria padrão se não existir

    context = {
        'associados': associados,
        'dashboard': {
            'recebido': total_recebido,
            'pendente': total_pendente,
            'inadimplentes': qtd_inadimplentes
        },
        'configuracao': configuracao, # Adiciona a configuração ao contexto
    }
    return render(request, 'core/lista_associados.html', context)

@login_required
def detalhe_associado(request, user_id):
    associado = get_object_or_404(Usuario, id=user_id)
    pagamentos = associado.pagamentos.all().order_by('-data_vencimento')
    context = {'associado': associado, 'pagamentos': pagamentos}
    return render(request, 'core/detalhe_associado.html', context)

@login_required
def declaracao_regularidade(request, user_id):
    associado = get_object_or_404(Usuario, id=user_id)
    
    # Verifica se existe ALGUM pagamento com status ATRASADO
    tem_pendencias = associado.pagamentos.filter(status='ATRASADO').exists()
    
    # Busca a configuração da associação para o cabeçalho
    configuracao = Configuracao.objects.first()
    if not configuracao:
        configuracao = Configuracao.objects.create() # Cria padrão se não existir

    context = {
        'associado': associado,
        'tem_pendencias': tem_pendencias,
        'hoje': datetime.date.today(),
        'configuracao': configuracao,
    }
    return render(request, 'core/declaracao.html', context)