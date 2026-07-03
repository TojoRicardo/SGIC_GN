// JavaScript pour le tableau de bord de centralisation

document.addEventListener('DOMContentLoaded', function() {
    // Charger les données du tableau de bord
    loadDashboardData();
    
    // Actualiser les données toutes les 30 secondes
    setInterval(loadDashboardData, 30000);
});

function loadDashboardData() {
    // Récupérer le token JWT depuis les cookies ou le localStorage
    const token = getAuthToken();
    
    if (!token) {
        console.error('Token d\'authentification non trouvé');
        return;
    }
    
    // Appeler l'API du tableau de bord
    fetch('/api/centralisation/dashboard/', {
        method: 'GET',
        headers: {
            'Authorization': 'Bearer ' + token,
            'Content-Type': 'application/json'
        }
    })
    .then(response => {
        if (!response.ok) {
            throw new Error('Erreur lors du chargement des données');
        }
        return response.json();
    })
    .then(data => {
        // Mettre à jour les statistiques globales
        updateGlobalStats(data);
        
        // Mettre à jour les statistiques par province
        updateProvinceStats(data.stats_par_province);
        
        // Mettre à jour les dernières activités
        updateActivities(data.dernieres_activites);
    })
    .catch(error => {
        console.error('Erreur:', error);
        document.getElementById('provinces-total').textContent = 'Erreur';
        document.getElementById('syncs-total').textContent = 'Erreur';
    });
}

function updateGlobalStats(data) {
    document.getElementById('provinces-total').textContent = data.provinces_total || 0;
    document.getElementById('syncs-total').textContent = data.synchronisations_total || 0;
    document.getElementById('syncs-recu').textContent = data.synchronisations_recu || 0;
    document.getElementById('syncs-traite').textContent = data.synchronisations_traite || 0;
    document.getElementById('syncs-erreur').textContent = data.synchronisations_erreur || 0;
    document.getElementById('syncs-rejete').textContent = data.synchronisations_rejete || 0;
}

function updateProvinceStats(stats) {
    const container = document.getElementById('stats-province-container');
    
    if (!stats || stats.length === 0) {
        container.innerHTML = '<p>Aucune statistique disponible</p>';
        return;
    }
    
    let html = '';
    stats.forEach(stat => {
        html += `
            <div class="province-stat">
                <strong>${stat.province__nom} (${stat.province__code})</strong>
                <div>
                    <span class="stat-badge total">Total: ${stat.total}</span>
                    <span class="stat-badge recu">Reçues: ${stat.recu}</span>
                    <span class="stat-badge traite">Traitées: ${stat.traite}</span>
                    <span class="stat-badge erreur">Erreurs: ${stat.erreur}</span>
                    <span class="stat-badge rejete">Rejetées: ${stat.rejete}</span>
                </div>
            </div>
        `;
    });
    
    container.innerHTML = html;
}

function updateActivities(activities) {
    const container = document.getElementById('activities-container');
    
    if (!activities || activities.length === 0) {
        container.innerHTML = '<p>Aucune activité récente</p>';
        return;
    }
    
    let html = '';
    activities.forEach(activity => {
        const date = new Date(activity.date_action);
        html += `
            <div class="activity-item">
                <div class="activity-date">${date.toLocaleString('fr-FR')}</div>
                <div class="activity-description">${activity.description}</div>
                <div class="activity-user">Par: ${activity.utilisateur_username || 'Système'}</div>
            </div>
        `;
    });
    
    container.innerHTML = html;
}

function getAuthToken() {
    // Essayer de récupérer le token depuis le localStorage
    let token = localStorage.getItem('auth_token');
    
    // Si pas trouvé, essayer depuis les cookies
    if (!token) {
        const cookies = document.cookie.split(';');
        for (let cookie of cookies) {
            const [name, value] = cookie.trim().split('=');
            if (name === 'auth_token') {
                token = value;
                break;
            }
        }
    }
    
    return token;
}

