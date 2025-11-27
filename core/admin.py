from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario, Endereco, Pagamento, Configuracao

class EnderecoInline(admin.TabularInline):
    model = Endereco
    extra = 0 # Não mostra linhas vazias extras

class CustomUserAdmin(UserAdmin):
    inlines = [EnderecoInline]
    
    # Adiciona nossos campos personalizados na tela de edição
    fieldsets = UserAdmin.fieldsets + (
        ('Informações Extras', {'fields': ('cpf', 'cnpj', 'telefone')}),
    )
    
    # O que aparece na lista de usuários (colunas da tabela)
    list_display = ('username', 'email', 'first_name', 'cpf', 'telefone', 'is_staff')
    
    # Campos que podem ser usados para pesquisa
    search_fields = ('username', 'first_name', 'cpf', 'email')


class PagamentoAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'valor', 'data_vencimento', 'status', 'comprovante')
    list_filter = ('status', 'data_vencimento') # Cria filtros laterais
    search_fields = ('usuario__username', 'usuario__cpf') # Permite buscar pagamento pelo nome do usuário


admin.site.register(Usuario, CustomUserAdmin)
admin.site.register(Pagamento, PagamentoAdmin)
admin.site.register(Configuracao)
