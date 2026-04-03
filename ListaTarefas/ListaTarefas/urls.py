"""
URL configuration for ListaTarefas project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

# 1. Importações padrão do Django para o painel administrativo e rotas.
from django.contrib import admin
from django.urls import path, include

# autenticação JWT
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# 2. Importa o motor de roteamento automático do Django Rest Framework.
from rest_framework import routers

# 3. Importa o ViewSet 
# O 'as taskviews' é um apelido para o código ficar mais curto e organizado.
from sistem.api import viewsets as taskviews

# 4. Cria o objeto do Roteador Padrão. 
# Ele é quem vai "inventar" as URLs de listar, criar, editar e deletar sozinho.
route = routers.DefaultRouter()

# 5. 'r'task'': Define que a URL no navegador/Postman será /task/
# 'taskviews.Taskviewsets': Diz qual classe deve responder quando alguém acessar /task/
# 'basename="Tarefa"': É um apelido interno para o Django se localizar (útil em projetos grandes).
route.register(r'task', taskviews.Taskviewsets, basename="Tarefa")

# 6. A LISTA DE PADRÕES DE URL:
urlpatterns = [
    # Rota padrão do painel do Django.
    path('admin/', admin.site.urls),

    # O 'include(route.urls)' pega TODAS as rotas que o Roteador criou (GET, POST, PUT, DELETE) e as injeta no seu projeto de uma vez só.
    path('', include(route.urls)),

    path("token/", TokenObtainPairView.as_view()),
    path("refresh/token/", TokenRefreshView.as_view())
]
