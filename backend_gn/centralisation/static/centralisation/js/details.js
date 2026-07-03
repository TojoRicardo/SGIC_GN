// JavaScript pour la page de détails de synchronisation

document.addEventListener('DOMContentLoaded', function() {
    // Formater le JSON pour un affichage plus lisible
    formatJSONContent();
});

function formatJSONContent() {
    const pre = document.getElementById('json-content');
    if (!pre) return;
    
    try {
        // Parser le JSON (supposant qu'il est déjà dans le format JSON)
        const jsonContent = pre.textContent;
        const parsed = JSON.parse(jsonContent);
        
        // Formater avec indentation
        pre.textContent = JSON.stringify(parsed, null, 2);
        
        // Ajouter la coloration syntaxique basique
        pre.innerHTML = highlightJSON(pre.textContent);
    } catch (e) {
        // Si ce n'est pas du JSON valide, laisser tel quel
        console.log('Contenu non-JSON ou erreur de parsing:', e);
    }
}

function highlightJSON(jsonString) {
    // Coloration syntaxique basique pour JSON
    return jsonString
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/("(\\u[a-zA-Z0-9]{4}|\\[^u]|[^\\"])*"(\s*:)?|\b(true|false|null)\b|-?\d+(?:\.\d*)?(?:[eE][+\-]?\d+)?)/g, function(match) {
            let cls = 'json-number';
            if (/^"/.test(match)) {
                if (/:$/.test(match)) {
                    cls = 'json-key';
                } else {
                    cls = 'json-string';
                }
            } else if (/true|false/.test(match)) {
                cls = 'json-boolean';
            } else if (/null/.test(match)) {
                cls = 'json-null';
            }
            return '<span class="' + cls + '">' + match + '</span>';
        });
}

