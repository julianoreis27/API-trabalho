from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView

urlpatterns = [
    # Painel de demonstração (página inicial). Não é um endpoint da API:
    # é uma página HTML que chama os 10 endpoints com JavaScript.
    path("", TemplateView.as_view(template_name="biblioteca/painel.html"), name="painel"),
    # Painel administrativo do Django (opcional, para visualizar a tabela)
    path("admin/", admin.site.urls),
    # Endpoints da API
    path("api/", include("biblioteca.urls")),
]
