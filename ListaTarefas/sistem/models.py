from django.db import models
from django.contrib.auth.models import User
from uuid import uuid4

class Task(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    id_tarefa = models.UUIDField (primary_key=True, default=uuid4, editable=False)
    tarefa = models.CharField(max_length=255)
    descricao = models.CharField(max_length=255, blank=True, null=True)
    status = models.BooleanField(default=False)

    criacao = models.DateTimeField(auto_now_add=True)
    atualizacao = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.tarefa

   
