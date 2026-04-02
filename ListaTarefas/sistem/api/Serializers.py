# 1. Importa a ferramenta de tradução (Serializer) do Django Rest Framework.
from rest_framework import serializers

# 2. Importa o Modelo (a tabela 'Task' do banco de dados).
from sistem.models import Task

# 3. Classe que herda de ModelSerializer.
# O 'ModelSerializer'lê os tipos de campos (Inteiro, Texto, Data) do banco e cria validações automáticas.
class TaskSerializer(serializers.ModelSerializer):
    
    # 4. A classe Meta passa as configurações para o 'motor' do Serializer.
    class Meta:
        # 5. Aqui diz para o django: "Este tradutor serve especificamente para a tabela Task".
        model = Task
        
        # 6. O "__all__" é um comando que diz ao Django: "Pegue TODAS as colunas que existem no banco de dados e transforme em campos do JSON".
        fields = "__all__"