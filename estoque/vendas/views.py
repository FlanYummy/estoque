from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import transaction
from .forms import VendaForm
from .models import Produto

def criar_venda(request):
    if request.method == 'POST':
        form = VendaForm(request.POST)
        if form.is_valid():
            venda = form.save(commit=False)
            produto = venda.produto
            if produto.estoque >= venda.quantidade:
                try:
                    with transaction.atomic():
                        produto.estoque -= venda.quantidade
                        produto.save()
                        venda.save()
                    messages.success(request, 'Venda criada com sucesso.')
                    return redirect('criar_venda')
                except Exception:
                    messages.error(request, 'Erro ao processar a venda.')
            else:
                messages.error(request, 'Estoque insuficiente para esta venda.')
    else:
        form = VendaForm()
    return render(request, 'vendas/venda_form.html', {'form': form})


