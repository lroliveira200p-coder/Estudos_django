
from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    path ('admin/', admin.site.urls),
    path ('', include('aluno.urls')),
    path ('user/', include('usuario.urls')),
]
