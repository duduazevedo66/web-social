from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger

from .models import Image
from .forms import ImageCreateForm

@login_required
def image_create(request):
    if request.method == 'POST':
        form = ImageCreateForm(data=request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            new_image = form.save(commit=False)
            new_image.user = request.user
            new_image.save()
            return redirect(new_image.get_absolute_url())
    else:
        form = ImageCreateForm(data=request.GET)
    
    return render(request, 'create.html', {'section': 'images', 'form': form})

def image_detail(request, id, slug):
    image = get_object_or_404(Image, id=id, slug=slug)
    return render(request, 'detail.html', {'section': 'images', 'image': image})

@login_required
@require_POST
def image_like(request):
    image_id = request.POST.get('id')
    action = request.POST.get('action')
    if image_id and action:
        try:
            image = Image.objects.get(id=image_id)
            if action == 'like':
                image.users_like.add(request.user)
            else:
                image.users_like.remove(request.user)
            return JsonResponse({'status': 'ok'})
        except Image.DoesNotExist:
            pass
    return JsonResponse({'status': 'error'})

def image_list(request):
    images = Image.objects.all()
    paginator = Paginator(images, 8)
    page = request.GET.get('page')
    try:
        images = paginator.page(page)
    except PageNotAnInteger:
        images = paginator.page(1)
    except EmptyPage:
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return HttpResponse('')
        images = paginator.page(paginator.num_pages)
    
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return render(request, 'list_ajax.html', {'section': 'images', 'images': images})
    
    return render(request, 'list.html', {'section': 'images', 'images': images})
# RESPONSÁVEL POR: conter toda a lógica de negócio do app images —
# criar/salvar imagem (image_create), exibir detalhe (image_detail),
# processar like/unlike via AJAX (image_like) e listar com paginação
# e suporte a scroll infinito (image_list).