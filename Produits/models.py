from django.db import models

class Categories(models.Model):
    """Le modèle Catégorie représente une catégorie de produits dans votre application."""
    name = models.CharField(max_length=250)

    def __str__(self):
        return self.name

class Produits(models.Model):
    """Le modèle Produits représente un produit dans votre application."""
    # Changé 'name' en 'nom' pour correspondre au template
    nom = models.CharField(max_length=100)
    categorie = models.ForeignKey(Categories, on_delete=models.CASCADE)
    # Changé 'price' en 'prix' pour correspondre au template
    prix = models.IntegerField()
    quantite = models.PositiveIntegerField()
    # Corrigé 'descrption' en 'description'
    description = models.TextField()
    date_ajout = models.DateTimeField(auto_now_add=True)
    date_expiration = models.DateField()
    # Corrigé la syntaxe pour l'image (optionnel)
    # image = models.ImageField(null=True, blank=True, upload_to='products/')

    class Meta: 
        ordering = ['-date_ajout']

    def __str__(self):
        return self.nom

    def statut_quantite(self):
        """Retourne la classe CSS selon la quantité"""
        if self.quantite == 0:
            return " red"
        elif self.quantite <= 10:
            return " orange"
        else:
            return " green"

class Customer(models.Model):
    """Le modèle Customer représente un client dans votre application."""
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class Vente(models.Model): 
    """Le modèle Vente représente une vente de produit dans votre application."""
    produit = models.ForeignKey(Produits, on_delete=models.CASCADE)
    sale_date = models.DateTimeField(auto_now_add=True)
    quantite = models.PositiveIntegerField()
    customer = models.CharField(max_length=100)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Vente de {self.produit.nom} - {self.customer}"

class Facture_Client(models.Model):
    """Le modèle Facture_Client représente une facture pour un client."""
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField()
    date_achat = models.DateTimeField(auto_now_add=False)
    total_amount = models.ForeignKey(Vente, on_delete=models.CASCADE)
    produit = models.ForeignKey(Produits, on_delete=models.CASCADE)  

    def __str__(self):
        return f"Le reçu de {self.customer.name} pour {self.produit.nom} le {self.date_achat.strftime('%Y-%m-%d')}"