from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('account/', include('account.urls')),
    path('social-auth/', include('social_django.urls', namespace='social')),
    path('images/', include('images.urls', namespace='images')),
    
    # Rota de login (o template será encontrado na pasta configurada no settings.py)
    path('account/login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    
    # Redireciona a raiz para o login
    path('', RedirectView.as_view(pattern_name='login', permanent=False)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)