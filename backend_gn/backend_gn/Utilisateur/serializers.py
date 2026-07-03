from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.core.exceptions import ValidationError as DjangoValidationError
from datetime import date
from .validators import validate_password_strength, validate_password_not_common, get_password_requirements_message

User = get_user_model()

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField(
        error_messages={
            'required': "L'adresse email est requise.",
            'invalid': "L'adresse email n'est pas valide.",
            'blank': "L'adresse email ne peut pas être vide."
        }
    )
    password = serializers.CharField(
        write_only=True,
        error_messages={
            'required': "Le mot de passe est requis.",
            'blank': "Le mot de passe ne peut pas être vide."
        }
    )

    def validate_email(self, value):
        """Valide le format de l'email"""
        if not value:
            raise serializers.ValidationError("L'adresse email est requise.")
        
        # Nettoyer l'email (supprimer espaces, mettre en minuscule)
        value = value.strip().lower()
        
        # Validation basique du format
        if '@' not in value or '.' not in value.split('@')[1]:
            raise serializers.ValidationError(
                "Format d'email invalide. Exemple: utilisateur@exemple.com"
            )
        
        return value

    def validate_password(self, value):
        """Valide que le mot de passe n'est pas vide"""
        if not value or not value.strip():
            raise serializers.ValidationError("Le mot de passe est requis.")
        return value

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        # Vérifier que l'email et le mot de passe sont fournis
        if not email:
            raise serializers.ValidationError({
                "email": "L'adresse email est requise."
            })
        
        if not password:
            raise serializers.ValidationError({
                "password": "Le mot de passe est requis."
            })

        # Vérifier si l'utilisateur existe
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError({
                "email": f"Aucun compte n'existe avec l'email '{email}'. Vérifiez votre adresse email."
            })

        # Vérifier si le compte est actif AVANT de vérifier le mot de passe
        if not user.is_active:
            raise serializers.ValidationError({
                "non_field_errors": "Ce compte a été désactivé. Veuillez contacter l'administrateur système."
            })

        # Vérifier le mot de passe
        if not user.check_password(password):
            raise serializers.ValidationError({
                "password": "Mot de passe incorrect. Veuillez réessayer."
            })

        # Mettre à jour la date de dernière connexion
        user.derniereConnexion = timezone.now()
        user.save(update_fields=['derniereConnexion'])

        data['user'] = user
        return data


class UtilisateurReadSerializer(serializers.ModelSerializer):
    """Serializer pour la lecture des utilisateurs (sans mot de passe)"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'matricule', 'nom', 'prenom', 
                  'telephone', 'dateNaissance', 'adresse', 'role', 'statut', 
                  'grade', 'dateCreation', 'derniereConnexion', 'is_active']
        read_only_fields = ['id', 'dateCreation', 'derniereConnexion']


class UtilisateurCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)  # Optionnel pour la mise à jour
    confirm_password = serializers.CharField(write_only=True, required=False)  # Si tu souhaites la confirmation

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'confirm_password', 
                  'matricule', 'nom', 'prenom', 'telephone', 'dateNaissance', 
                  'adresse', 'role', 'statut', 'grade', 'is_active']
        extra_kwargs = {
            'password': {'required': False},  # Pas obligatoire lors de la mise à jour
        }

    def validate_password(self, value):
        """Valide la force du mot de passe lors de la création/mise à jour"""
        if value:  # Seulement valider si un mot de passe est fourni
            try:
                validate_password_strength(value)
                validate_password_not_common(value)
            except DjangoValidationError as e:
                raise serializers.ValidationError(str(e))
        return value

    def validate(self, data):
        password = data.get('password')
        confirm_password = data.get('confirm_password')
        
        # Vérifier que les mots de passe correspondent
        if confirm_password is not None and password != confirm_password:
            raise serializers.ValidationError({
                "confirm_password": "Les mots de passe ne correspondent pas."
            })
        
        # Pour la création, le mot de passe est obligatoire
        if not self.instance and not password:
            raise serializers.ValidationError({
                "password": "Le mot de passe est requis lors de la création d'un utilisateur."
            })
        
        return data

    def validate_email(self, value):
        qs = User.objects.filter(email=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError("Cet email est déjà utilisé.")
        return value

    def validate_username(self, value):
        qs = User.objects.filter(username=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError("Ce nom d'utilisateur existe déjà.")
        return value

    def validate_matricule(self, value):
        if value:
            qs = User.objects.filter(matricule=value)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError("Ce matricule est déjà utilisé.")
        return value

    def validate_telephone(self, value):
        if value:
            qs = User.objects.filter(telephone=value)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError("Ce contact est déjà utilisé.")
        return value

    def create(self, validated_data):
        validated_data.pop('confirm_password', None)
        password = validated_data.pop('password')
        validated_data['dateCreation'] = date.today()
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

    def update(self, instance, validated_data):
        validated_data.pop('confirm_password', None)
        password = validated_data.pop('password', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if password:
            instance.set_password(password)
        instance.save()
        return instance


class ChangePasswordSerializer(serializers.Serializer):
    """Serializer pour le changement de mot de passe dans le profil utilisateur"""
    old_password = serializers.CharField(
        write_only=True,
        required=True,
        error_messages={
            'required': "L'ancien mot de passe est requis.",
            'blank': "L'ancien mot de passe ne peut pas être vide."
        }
    )
    new_password = serializers.CharField(
        write_only=True,
        required=True,
        error_messages={
            'required': "Le nouveau mot de passe est requis.",
            'blank': "Le nouveau mot de passe ne peut pas être vide."
        },
        help_text=get_password_requirements_message()
    )
    confirm_password = serializers.CharField(
        write_only=True,
        required=True,
        error_messages={
            'required': "La confirmation du mot de passe est requise.",
            'blank': "La confirmation du mot de passe ne peut pas être vide."
        }
    )

    def validate_old_password(self, value):
        """Vérifie que l'ancien mot de passe est correct"""
        user = self.context['request'].user
        if not user.check_password(value):
            raise serializers.ValidationError("L'ancien mot de passe est incorrect.")
        return value

    def validate_new_password(self, value):
        """Valide la force du nouveau mot de passe"""
        try:
            validate_password_strength(value)
            validate_password_not_common(value)
        except DjangoValidationError as e:
            raise serializers.ValidationError(str(e))
        return value

    def validate(self, data):
        """Vérifie que le nouveau mot de passe et sa confirmation correspondent"""
        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError({
                "confirm_password": "Les mots de passe ne correspondent pas."
            })
        
        # Vérifier que le nouveau mot de passe est différent de l'ancien
        if data['old_password'] == data['new_password']:
            raise serializers.ValidationError({
                "new_password": "Le nouveau mot de passe doit être différent de l'ancien."
            })
        
        return data

    def save(self, **kwargs):
        """Enregistre le nouveau mot de passe"""
        user = self.context['request'].user
        user.set_password(self.validated_data['new_password'])
        user.save()
        return user
