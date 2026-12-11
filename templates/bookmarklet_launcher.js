$(document).ready(function(){
    $('a.like').click(function(e){
        e.preventDefault();
        $.post('/images/like/', {  // Note: Caminho fixo, sem Django
            id: $(this).data('id'),
            action: $(this).data('action')
        },
        function(data){
            if (data['status'] == 'ok') {
                var previous_action = $('a.like').data('action');
                $('a.like').data('action', previous_action == 'like' ? 'unlike' : 'like');
                $('a.like').text(previous_action == 'like' ? 'Descurtir' : 'Curtir');
                var previous_likes = parseInt($('span.count .total').text());
                $('span.count .total').text(previous_action == 'like' ? previous_likes + 1 : previous_likes - 1);
            }
        });
    });
});
// RESPONSÁVEL POR: ser o "launcher" salvo como favorito pelo usuário —
// ele carrega o bookmarklet.js real com parâmetro anti-cache, garantindo
// que o usuário sempre execute a versão mais recente do script.