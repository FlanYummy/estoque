from django.db import models
from django.core.validators import MinValueValidator

class Cliente(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Produto(models.Model):
    nome = models.CharField(max_length=100)
    estoque = models.IntegerField(default=0)

    def __str__(self):
        return self.nome

class Venda(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.IntegerField(validators=[MinValueValidator(1)])
    data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Venda de {self.quantidade} {self.produto} para {self.cliente}"
