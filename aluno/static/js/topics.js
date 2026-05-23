// Função para alternar visibilidade das entradas
function toggleTopic(element) {
    const entriesContainer = element.nextElementSibling;
    const toggle = element.querySelector('.topic-toggle');
    
    // Fechar todos os outros tópicos (acordeão)
    document.querySelectorAll('.entries-container.active').forEach(el => {
        if (el !== entriesContainer) {
            el.classList.remove('active');
            el.previousElementSibling.classList.remove('active');
            el.previousElementSibling.querySelector('.topic-toggle').classList.remove('active');
        }
    });
    
    // Alternar o tópico clicado
    entriesContainer.classList.toggle('active');
    element.classList.toggle('active');
    toggle.classList.toggle('active');
}

// Inicializar quando DOM estiver pronto
document.addEventListener('DOMContentLoaded', function() {
    // Adicionar listeners aos headers dos tópicos
    const topicHeaders = document.querySelectorAll('.topic-header');
    topicHeaders.forEach(header => {
        header.addEventListener('click', function() {
            toggleTopic(this);
        });
        // Permitir navegação com teclado (Enter)
        header.addEventListener('keypress', function(e) {
            if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                toggleTopic(this);
            }
        });
    });
});
