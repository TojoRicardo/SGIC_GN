"""
Models for criminal app
Modèles pour la gestion des criminels et des fiches criminelles
"""
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Criminal(models.Model):
    """Représente un criminel dans le système"""
    SEXE_CHOICES = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
    ]
    
    STATUS_CHOICES = [
        ('RECHERCHE', 'Recherché'),
        ('INCARCERE', 'Incarcéré'),
        ('LIBERE', 'Libéré'),
        ('DECEDE', 'Décédé'),
    ]
    
    # Informations personnelles
    nom = models.CharField(max_length=100, verbose_name="Nom")
    prenom = models.CharField(max_length=100, verbose_name="Prénom")
    nom_pere = models.CharField(max_length=100, blank=True, verbose_name="Nom du père")
    nom_mere = models.CharField(max_length=100, blank=True, verbose_name="Nom de la mère")
    date_naissance = models.DateField(null=True, blank=True, verbose_name="Date de naissance")
    lieu_naissance = models.CharField(max_length=200, blank=True, verbose_name="Lieu de naissance")
    sexe = models.CharField(max_length=1, choices=SEXE_CHOICES, verbose_name="Sexe")
    
    # Identification
    numero_identite = models.CharField(max_length=50, blank=True, verbose_name="Numéro d'identité")
    surnoms = models.TextField(blank=True, verbose_name="Surnoms/Alias")
    
    # Caractéristiques physiques
    taille = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name="Taille (cm)")
    poids = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name="Poids (kg)")
    couleur_yeux = models.CharField(max_length=50, blank=True, verbose_name="Couleur des yeux")
    couleur_cheveux = models.CharField(max_length=50, blank=True, verbose_name="Couleur des cheveux")
    signes_distinctifs = models.TextField(blank=True, verbose_name="Signes distinctifs")
    
    # Adresse et contact
    adresse_actuelle = models.TextField(blank=True, verbose_name="Adresse actuelle")
    wilaya = models.CharField(max_length=100, blank=True, verbose_name="Wilaya")
    commune = models.CharField(max_length=100, blank=True, verbose_name="Commune")
    telephone = models.CharField(max_length=20, blank=True, verbose_name="Téléphone")
    
    # Photo
    photo = models.ImageField(upload_to='criminals/photos/', blank=True, null=True, verbose_name="Photo")
    
    # Statut
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='RECHERCHE', verbose_name="Statut")
    niveau_dangerosité = models.IntegerField(default=1, verbose_name="Niveau de dangerosité (1-10)")
    
    # Métadonnées
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='criminals_created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Criminel"
        verbose_name_plural = "Criminels"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.nom} {self.prenom}"


class FicheCriminelle(models.Model):
    """Fiche criminelle complète d'un individu"""
    criminel = models.OneToOneField(Criminal, on_delete=models.CASCADE, related_name='fiche')
    numero_fiche = models.CharField(max_length=50, unique=True, verbose_name="Numéro de fiche")
    date_creation = models.DateField(auto_now_add=True, verbose_name="Date de création")
    
    # Informations complémentaires
    profession = models.CharField(max_length=200, blank=True, verbose_name="Profession")
    niveau_education = models.CharField(max_length=100, blank=True, verbose_name="Niveau d'éducation")
    situation_familiale = models.CharField(max_length=100, blank=True, verbose_name="Situation familiale")
    
    # Historique
    premiere_arrestation = models.DateField(null=True, blank=True, verbose_name="Première arrestation")
    nombre_arrestations = models.IntegerField(default=0, verbose_name="Nombre d'arrestations")
    
    # QR Code pour identification rapide
    qr_code = models.ImageField(upload_to='criminals/qr_codes/', blank=True, null=True, verbose_name="QR Code")
    
    # Notes
    notes = models.TextField(blank=True, verbose_name="Notes")
    
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Fiche Criminelle"
        verbose_name_plural = "Fiches Criminelles"
    
    def __str__(self):
        return f"Fiche {self.numero_fiche} - {self.criminel}"


class Antecedent(models.Model):
    """Antécédent criminel"""
    TYPE_CHOICES = [
        ('DELIT', 'Délit'),
        ('CRIME', 'Crime'),
        ('CONTRAVENTION', 'Contravention'),
    ]
    
    criminel = models.ForeignKey(Criminal, on_delete=models.CASCADE, related_name='antecedents')
    type_infraction = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Type d'infraction")
    description = models.TextField(verbose_name="Description")
    date_infraction = models.DateField(verbose_name="Date de l'infraction")
    lieu_infraction = models.CharField(max_length=200, blank=True, verbose_name="Lieu de l'infraction")
    
    # Jugement
    date_jugement = models.DateField(null=True, blank=True, verbose_name="Date du jugement")
    tribunal = models.CharField(max_length=200, blank=True, verbose_name="Tribunal")
    peine_prononcee = models.TextField(blank=True, verbose_name="Peine prononcée")
    duree_peine_mois = models.IntegerField(null=True, blank=True, verbose_name="Durée de la peine (mois)")
    
    # Exécution de la peine
    date_debut_detention = models.DateField(null=True, blank=True, verbose_name="Date début détention")
    date_fin_detention = models.DateField(null=True, blank=True, verbose_name="Date fin détention")
    lieu_detention = models.CharField(max_length=200, blank=True, verbose_name="Lieu de détention")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Antécédent"
        verbose_name_plural = "Antécédents"
        ordering = ['-date_infraction']
    
    def __str__(self):
        return f"{self.criminel} - {self.description[:50]}"

