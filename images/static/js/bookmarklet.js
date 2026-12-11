(function(){
  var siteUrl = '//127.0.0.1:8000/';
  var styleUrl = siteUrl + 'static/css/bookmarklet.css';
  var minWidth = 250;
  var minHeight = 250;

  var head = document.getElementsByTagName('head')[0];
  var link = document.createElement('link');
  link.rel = 'stylesheet';
  link.type = 'text/css';
  link.href = styleUrl + '?r=' + Math.floor(Math.random()*9999999999999999);
  head.appendChild(link);

  var body = document.getElementsByTagName('body')[0];
  var box = document.createElement('div');
  box.id = 'bookmarklet';
  body.appendChild(box);
  var html = '<h1>Select an image to bookmark:</h1><div class="images">';

  var images = document.querySelectorAll('img');
  images.forEach(function(image) {
    if (image.naturalWidth > minWidth && image.naturalHeight > minHeight) {
      html += '<a href="' + siteUrl + 'images/create/?url=' +
              encodeURIComponent(image.src) + '&title=' +
              encodeURIComponent(document.title) + '">' +
              '<img src="' + image.src + '" alt="' + image.alt + '">' +
              '</a>';
    }
  });
  html += '</div>';
  box.innerHTML = html;
})();

// RESPONSÁVEL POR: rodar no site externo quando o usuário clica no favorito — injetar CSS, criar um overlay e listar as imagens da página para que o usuário escolha qual quer salvar, redirecionando para /images/create/.