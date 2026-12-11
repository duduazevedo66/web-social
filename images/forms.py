import urllib.request
from django import forms
from django.core.files.base import ContentFile
from django.utils.text import slugify
from .models import Image

class ImageCreateForm(forms.ModelForm):
    class Meta:
        model = Image
        fields = ['title', 'url', 'description']

    def clean_url(self):
        url = self.cleaned_data['url']
        valid_extensions = ['jpg', 'jpeg', 'png']
        clean_url = url.split('?')[0]
        if '.' not in clean_url:
            raise forms.ValidationError('A URL não tem uma extensão válida.')
        extension = clean_url.rsplit('.', 1)[1].lower()
        if extension not in valid_extensions:
            raise forms.ValidationError('A URL precisa terminar em .jpg, .jpeg ou .png.')
        return url

    def save(self, force_insert=False, force_update=False, commit=True):
        image = super().save(commit=False)
        image_url = self.cleaned_data['url']
        name = slugify(image.title)
        extension = image_url.split('?')[0].rsplit('.', 1)[1].lower()
        image_name = f'{name}.{extension}'

      
        req = urllib.request.Request(
            image_url, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
        )
        
        try:
            with urllib.request.urlopen(req, timeout=15) as response:
                image_content = response.read()
        except Exception as e:
            raise forms.ValidationError(f'Falha ao baixar a imagem: {e}')

        image.image.save(
            image_name,
            ContentFile(image_content),
            save=False
        )

        if commit:
            image.save()
        return image