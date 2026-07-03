"""
Models for investigation app
Modèles pour la gestion des enquêtes et infractions
"""
from django.db import models
from django.contrib.auth import get_user_model
from criminal.models import Criminal

User = get_user_model()


class TypeInfraction(models.Model):
    """Types d'infractions"""
    nom = models.CharField(max_length=200, verbose_name="Nom")
    code = models.CharField(max_length=50, unique=True, verbose_name="Code")
    categorie = models.CharField(max_length=100, verbose_name="Catégorie")
    gravite = models.IntegerField(default=1, verbose_name="Gravité (1-10)")
    description = models.TextField(blank=True, verbose_name="Description")
    
    class Meta:
        verbose_name = "Type d'Infraction"
        verbose_name_plural = "Types d'Infractions"
        ordering = ['categorie', 'nom']
    
    def __str__(self):
        return f"{self.nom} ({self.code})"


class Enquete(models.Model):
    """Représente une enquête"""
    STATUS_CHOICES = [
        ('OUVERTE', 'Ouverte'),
        ('EN_COURS', 'En cours'),
        ('SUSPENDUE', 'Suspendue'),
        ('CLOTUREE', 'Clôturée'),
        ('CLASSEE', 'Classée sans suite'),
    ]
    
    PRIORITE_CHOICES = [
        ('BASSE', 'Basse'),
        ('NORMALE', 'Normale'),
        ('HAUTE', 'Haute'),
        ('URGENTE', 'Urgente'),
    ]
    
    numero_enquete = models.CharField(max_length=100, unique=True, verbose_name="Numéro d'enquête")
    titre = models.CharField(max_length=300, verbose_name="Titre")
    description = models.TextField(verbose_name="Description")
    
    # Dates
    date_ouverture = models.DateField(verbose_name="Date d'ouverture")
    date_cloture = models.DateField(null=True, blank=True, verbose_name="Date de clôture")
    
    # Statut et priorité
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='OUVERTE', verbose_name="Statut")
    priorite = models.CharField(max_length=20, choices=PRIORITE_CHOICES, default='NORMALE', verbose_name="Priorité")
    
    # Localisation
    lieu_infraction = models.CharField(max_length=300, blank=True, verbose_name="Lieu de l'infraction")
    wilaya = models.CharField(max_length=100, blank=True, verbose_name="Wilaya")
    commune = models.CharField(max_length=100, blank=True, verbose_name="Commune")
    
    # Responsables
    enqueteur_principal = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='enquetes_principales',
        verbose_name="Enquêteur principal"
    )
    equipe = models.ManyToManyField(
        User,
        related_name='enquetes_equipe',
        blank=True,
        verbose_name="Équipe d'enquête"
    )
    
    # Documents
    rapport_final = models.FileField(
        upload_to='investigations/rapports/',
        blank=True,
        null=True,
        verbose_name="Rapport final"
    )
    
    # Métadonnées
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='enquetes_created'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Enquête"
        verbose_name_plural = "Enquêtes"
        ordering = ['-date_ouverture']
    
    def __str__(self):
        return f"{self.numero_enquete} - {self.titre}"


class Infraction(models.Model):
    """Infraction liée à une enquête"""
    enquete = models.ForeignKey(
        Enquete,
        on_delete=models.CASCADE,
        related_name='infractions',
        verbose_name="Enquête"
    )
    type_infraction = models.ForeignKey(
        TypeInfraction,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="Type d'infraction"
    )
    
    date_infraction = models.DateTimeField(verbose_name="Date de l'infraction")
    lieu_infraction = models.CharField(max_length=300, verbose_name="Lieu")
    description_faits = models.TextField(verbose_name="Description des faits")
    
    # Victimes
    nombre_victimes = models.IntegerField(default=0, verbose_name="Nombre de victimes")
    victimes_details = models.TextField(blank=True, verbose_name="Détails des victimes")
    
    # Dommages
    dommages_materiels = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="Dommages matériels (DZD)"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Infraction"
        verbose_name_plural = "Infractions"
        ordering = ['-date_infraction']
    
    def __str__(self):
        return f"{self.type_infraction} - {self.date_infraction.strftime('%d/%m/%Y')}"


class Suspect(models.Model):
    """Suspect dans une enquête"""
    STATUS_CHOICES = [
        ('RECHERCHE', 'Recherché'),
        ('GARDE_VUE', 'En garde à vue'),
        ('INCARCERE', 'Incarcéré'),
        ('LIBERE', 'Libéré'),
        ('INNOCENTE', 'Innocenté'),
    ]
    
    enquete = models.ForeignKey(
        Enquete,
        on_delete=models.CASCADE,
        related_name='suspects',
        verbose_name="Enquête"
    )
    criminel = models.ForeignKey(
        Criminal,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='enquetes_suspect',
        verbose_name="Criminel (si enregistré)"
    )
    
    # Si le suspect n'est pas encore dans la base criminelle
    nom = models.CharField(max_length=100, blank=True, verbose_name="Nom")
    prenom = models.CharField(max_length=100, blank=True, verbose_name="Prénom")
    description = models.TextField(blank=True, verbose_name="Description")
    
    # Statut
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='RECHERCHE',
        verbose_name="Statut"
    )
    role_presume = models.CharField(max_length=200, blank=True, verbose_name="Rôle présumé")
    niveau_implication = models.IntegerField(default=5, verbose_name="Niveau d'implication (1-10)")
    
    # Dates importantes
    date_interpellation = models.DateTimeField(null=True, blank=True, verbose_name="Date d'interpellation")
    date_liberation = models.DateTimeField(null=True, blank=True, verbose_name="Date de libération")
    
    # Témoignages et preuves
    temoignages = models.TextField(blank=True, verbose_name="Témoignages")
    alibis = models.TextField(blank=True, verbose_name="Alibis")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Suspect"
        verbose_name_plural = "Suspects"
    
    def __str__(self):
        if self.criminel:
            return f"{self.criminel} - {self.enquete.numero_enquete}"
        return f"{self.nom} {self.prenom} - {self.enquete.numero_enquete}"

