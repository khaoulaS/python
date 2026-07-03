from django.db import models

class Vendeur(models.Model): 
   nom = models.CharField(max_length=100) 
 
   def __str__(self): 
       return self.nom 
 
 
class Client(models.Model): 
   nom = models.CharField(max_length=100) 
   vendeur = models.ForeignKey(Vendeur, on_delete=models.CASCADE) 
 
   def __str__(self): 
       return self.nom 
 
 
class CommandeGlobale(models.Model): 
   description = models.CharField(max_length=200) 
   montant_total = models.FloatField() 
   date = models.DateField() 
 
   def __str__(self): 
       return self.description 
 
class Repartition(models.Model):
    commande = models.ForeignKey(CommandeGlobale, on_delete=models.CASCADE)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    montant_part = models.FloatField()
    montant_recu = models.FloatField(default=0)

    @property
    def reste(self):
        return self.montant_part - self.montant_recu

    def __str__(self):
        return f"{self.client} - {self.commande}"
