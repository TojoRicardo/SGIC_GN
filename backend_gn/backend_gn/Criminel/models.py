from django.db import models
from datetime import datetime
import os
from django.utils.text import slugify


def upload_photo_criminel(instance, filename):
    """
    Génère le chemin de stockage personnalisé pour la photo du criminel.
    Format: criminels/photos/{numero_fiche}_{nom}_{prenom}.{extension}
    Exemple: criminels/photos/001-CIE_2-RJ_DUPONT_Jean.jpg
    """
    # Récupérer l'extension du fichier
    ext = filename.split('.')[-1].lower()
    
    # Créer le nom du fichier basé sur le numéro de fiche et le nom
    numero_fiche_slug = slugify(instance.numero_fiche) if instance.numero_fiche else 'sans-numero'
    nom_slug = slugify(instance.nom) if instance.nom else 'inconnu'
    prenom_slug = slugify(instance.prenom) if instance.prenom else ''
    
    # Construire le nom du fichier
    if prenom_slug:
        nouveau_nom = f"{numero_fiche_slug}_{nom_slug}_{prenom_slug}.{ext}"
    else:
        nouveau_nom = f"{numero_fiche_slug}_{nom_slug}.{ext}"
    
    # Retourner le chemin complet
    return os.path.join('criminels', 'photos', nouveau_nom)


class RefStatutFiche(models.Model):
    """
    Table de référence pour les statuts des fiches criminelles
    Exemples: Actif, Archivé, En révision, etc.
    """
    code = models.CharField(max_length=20, unique=True)
    libelle = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    actif = models.BooleanField(default=True)
    ordre = models.IntegerField(default=0)
    
    class Meta:
        db_table = 'ref_statut_fiche'
        verbose_name = "Statut de fiche"
        verbose_name_plural = "Statuts de fiches"
        ordering = ['ordre', 'libelle']
    
    def __str__(self):
        return self.libelle


class RefTypeInfraction(models.Model):
    """
    Table de référence pour les types d'infractions
    Exemples: Vol, Agression, Fraude, etc.
    """
    code = models.CharField(max_length=20, unique=True)
    libelle = models.CharField(max_length=100)
    categorie = models.CharField(max_length=100, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    actif = models.BooleanField(default=True)
    ordre = models.IntegerField(default=0)
    
    class Meta:
        db_table = 'ref_type_infraction'
        verbose_name = "Type d'infraction"
        verbose_name_plural = "Types d'infractions"
        ordering = ['ordre', 'libelle']
    
    def __str__(self):
        return self.libelle


class RefStatutAffaire(models.Model):
    """
    Table de référence pour les statuts des affaires
    Exemples: En cours, Classée, Jugée, etc.
    """
    code = models.CharField(max_length=20, unique=True)
    libelle = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    actif = models.BooleanField(default=True)
    ordre = models.IntegerField(default=0)
    couleur = models.CharField(max_length=7, default='#6c757d', help_text="Couleur hexadécimale")
    
    class Meta:
        db_table = 'ref_statut_affaire'
        verbose_name = "Statut d'affaire"
        verbose_name_plural = "Statuts d'affaires"
        ordering = ['ordre', 'libelle']
    
    def __str__(self):
        return self.libelle



class CriminalFicheCriminelle(models.Model):
    """
    Fiche criminelle complète d'un individu
    """
    SEXE_CHOICES = [
        ('H', 'Homme'),
        ('F', 'Femme'),
    ]
    
    CORPULENCE_CHOICES = [
        ('mince', 'Mince'),
        ('normale', 'Normale'),
        ('forte', 'Forte'),
        ('obese', 'Obèse'),
    ]
    
    CHEVEUX_CHOICES = [
        ('noirs', 'Noirs'),
        ('bruns', 'Bruns'),
        ('chatains', 'Châtains'),
        ('blonds', 'Blonds'),
        ('roux', 'Roux'),
        ('gris', 'Gris'),
        ('blancs', 'Blancs'),
        ('chauves', 'Chauves'),
    ]
    
    VISAGE_CHOICES = [
        ('ovale', 'Ovale'),
        ('rond', 'Rond'),
        ('carre', 'Carré'),
        ('allonge', 'Allongé'),
        ('triangulaire', 'Triangulaire'),
    ]
    
    BARBE_CHOICES = [
        ('aucune', 'Aucune'),
        ('courte', 'Courte'),
        ('longue', 'Longue'),
        ('moustache', 'Moustache'),
        ('bouc', 'Bouc'),
    ]
    
    NIVEAU_DANGER_CHOICES = [
        (1, 'Faible'),
        (2, 'Modéré'),
        (3, 'Élevé'),
        (4, 'Très Élevé'),
        (5, 'Extrême'),
    ]
    
    # ========== INFORMATIONS GÉNÉRALES ==========
    numero_fiche = models.CharField(max_length=50, unique=True, verbose_name="Numéro de fiche")
    nom = models.CharField(max_length=100, verbose_name="Nom")
    prenom = models.CharField(max_length=100, verbose_name="Prénom")
    surnom = models.CharField(max_length=100, blank=True, null=True, verbose_name="Surnom/Alias")
    sexe = models.CharField(max_length=10, choices=SEXE_CHOICES, verbose_name="Sexe")
    date_naissance = models.DateField(blank=True, null=True, verbose_name="Date de naissance")
    lieu_naissance = models.CharField(max_length=255, blank=True, null=True, verbose_name="Lieu de naissance")
    nationalite = models.CharField(max_length=100, blank=True, null=True, verbose_name="Nationalité")
    cin = models.CharField(max_length=15, blank=True, null=True, verbose_name="CIN (Carte d'Identité Nationale)", help_text="Format: XXX XXX XXX XXX (12 chiffres)")
    photo = models.ImageField(upload_to=upload_photo_criminel, blank=True, null=True, verbose_name="Photo", help_text="La photo sera automatiquement nommée avec le numéro de fiche et le nom du criminel")
    
    # ========== DESCRIPTION PHYSIQUE ==========
    corpulence = models.CharField(max_length=50, choices=CORPULENCE_CHOICES, blank=True, null=True, verbose_name="Corpulence")
    cheveux = models.CharField(max_length=50, choices=CHEVEUX_CHOICES, blank=True, null=True, verbose_name="Cheveux")
    visage = models.CharField(max_length=50, choices=VISAGE_CHOICES, blank=True, null=True, verbose_name="Forme du visage")
    barbe = models.CharField(max_length=50, choices=BARBE_CHOICES, blank=True, null=True, verbose_name="Barbe/Moustache")
    marques_particulieres = models.TextField(blank=True, null=True, verbose_name="Marque(s) particulière(s)")
    
    # ========== FILIATION ==========
    nom_pere = models.CharField(max_length=100, blank=True, null=True, verbose_name="Nom du père")
    nom_mere = models.CharField(max_length=100, blank=True, null=True, verbose_name="Nom de la mère")
    
    # ========== COORDONNÉES ==========
    adresse = models.CharField(max_length=255, blank=True, null=True, verbose_name="Adresse")
    contact = models.CharField(max_length=100, blank=True, null=True, verbose_name="Contact/Téléphone")
    
    # ========== INFORMATIONS PROFESSIONNELLES ==========
    profession = models.CharField(max_length=100, blank=True, null=True, verbose_name="Profession")
    service_militaire = models.CharField(max_length=255, blank=True, null=True, verbose_name="Service militaire")
    
    # ========== INFORMATIONS JUDICIAIRES ==========
    motif_arrestation = models.TextField(blank=True, null=True, verbose_name="Motif de l'arrestation")
    date_arrestation = models.DateField(blank=True, null=True, verbose_name="Date d'arrestation")
    lieu_arrestation = models.CharField(max_length=255, blank=True, null=True, verbose_name="Lieu d'arrestation")
    unite_saisie = models.CharField(max_length=255, blank=True, null=True, verbose_name="Unité saisie de l'affaire")
    reference_pv = models.CharField(max_length=100, blank=True, null=True, verbose_name="Référence P.V (Procès-Verbal)")
    suite_judiciaire = models.TextField(blank=True, null=True, verbose_name="Suite judiciaire")
    peine_encourue = models.CharField(max_length=255, blank=True, null=True, verbose_name="Peine encourue")
    antecedent_judiciaire = models.TextField(blank=True, null=True, verbose_name="Antécédent judiciaire")
    
    # ========== STATUT ET MÉTADONNÉES ==========
    niveau_danger = models.IntegerField(
        choices=NIVEAU_DANGER_CHOICES,
        default=2,
        verbose_name="Niveau de danger",
        help_text="Évaluation du niveau de dangerosité (1=Faible, 5=Extrême)"
    )
    statut_fiche = models.ForeignKey(
        RefStatutFiche, 
        on_delete=models.SET_NULL, 
        null=True,
        blank=True,
        related_name='fiches_criminelles',
        verbose_name="Statut de la fiche"
    )
    date_creation = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    date_enregistrement = models.DateTimeField(auto_now_add=True, verbose_name="Date d'enregistrement")  # Alias pour compatibilité
    date_modification = models.DateTimeField(auto_now=True, verbose_name="Date de modification")

    class Meta:
        db_table = 'criminal_fiche_criminelle'
        verbose_name = "Fiche criminelle"
        verbose_name_plural = "Fiches criminelles"
        ordering = ['-date_creation']
        indexes = [
            models.Index(fields=['numero_fiche']),
            models.Index(fields=['nom', 'prenom']),
            models.Index(fields=['-date_creation']),
        ]

    def __str__(self):
        if self.prenom:
            return f"{self.nom} {self.prenom}"
        return self.nom
    
    @staticmethod
    def generer_numero_fiche():
        """
        Génère un numéro de fiche au format XXX-CIE/2-RJ
        où XXX est un compteur séquentiel qui se réinitialise chaque 1er janvier
        """
        annee_actuelle = datetime.now().year
        
        # Chercher la dernière fiche créée cette année
        derniere_fiche = CriminalFicheCriminelle.objects.filter(
            date_creation__year=annee_actuelle
        ).order_by('-numero_fiche').first()
        
        if derniere_fiche and derniere_fiche.numero_fiche:
            # Extraire le numéro séquentiel (les 3 premiers chiffres)
            try:
                numero_seq = int(derniere_fiche.numero_fiche.split('-')[0])
                nouveau_numero = numero_seq + 1
            except (ValueError, IndexError):
                # En cas d'erreur, commencer à 1
                nouveau_numero = 1
        else:
            # Première fiche de l'année
            nouveau_numero = 1
        
        # Formater le numéro sur 3 chiffres avec des zéros devant
        return f"{nouveau_numero:03d}-CIE/2-RJ"
    
    def save(self, *args, **kwargs):
        """
        Surcharge de la méthode save pour générer automatiquement le numéro de fiche
        """
        if not self.numero_fiche:
            self.numero_fiche = self.generer_numero_fiche()
        super().save(*args, **kwargs)


class CriminalTypeInfraction(models.Model):
    """
    Type d'infraction détaillé avec gravité et peines
    """
    code = models.CharField(max_length=20, unique=True)
    libelle = models.CharField(max_length=200)
    type_infraction = models.ForeignKey(
        RefTypeInfraction, 
        on_delete=models.SET_NULL, 
        null=True,
        related_name='types_infractions_detailles'
    )
    gravite = models.IntegerField(
        default=1, 
        help_text="Niveau de gravité de 1 à 10"
    )
    description = models.TextField(blank=True, null=True)
    peine_minimale = models.CharField(max_length=100, blank=True, null=True)
    peine_maximale = models.CharField(max_length=100, blank=True, null=True)
    article_loi = models.CharField(
        max_length=50, 
        blank=True, 
        null=True,
        help_text="Référence de l'article de loi"
    )
    actif = models.BooleanField(default=True)
    couleur = models.CharField(
        max_length=7, 
        default='#6c757d',
        help_text="Couleur hexadécimale pour l'affichage"
    )
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'criminal_type_infraction'
        verbose_name = "Type d'infraction détaillé"
        verbose_name_plural = "Types d'infractions détaillés"
        ordering = ['-gravite', 'libelle']
        indexes = [
            models.Index(fields=['code']),
            models.Index(fields=['gravite']),
        ]

    def __str__(self):
        return self.libelle


class CriminalInfraction(models.Model):
    """
    Infraction commise par un criminel
    """
    fiche = models.ForeignKey(
        CriminalFicheCriminelle, 
        on_delete=models.CASCADE, 
        related_name='infractions'
    )
    type_infraction = models.ForeignKey(
        CriminalTypeInfraction, 
        on_delete=models.SET_NULL, 
        null=True,
        related_name='infractions'
    )
    date_infraction = models.DateField()
    lieu = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    statut_affaire = models.ForeignKey(
        RefStatutAffaire, 
        on_delete=models.SET_NULL, 
        null=True,
        related_name='infractions'
    )
    date_enregistrement = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'criminal_infraction'
        verbose_name = "Infraction"
        verbose_name_plural = "Infractions"
        ordering = ['-date_infraction']
        indexes = [
            models.Index(fields=['fiche', '-date_infraction']),
            models.Index(fields=['date_infraction']),
        ]

    def __str__(self):
        return f"{self.type_infraction} - {self.fiche.nom}"
