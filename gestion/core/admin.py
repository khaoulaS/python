from django.contrib import admin
from .models import *

class RepartitionAdmin(admin.ModelAdmin):
    list_display = ('client', 'commande', 'montant_part', 'montant_recu', 'reste')
    list_filter = ('commande',)

admin.site.register(Repartition, RepartitionAdmin)
admin.site.register(Client)
admin.site.register(Vendeur)
admin.site.register(CommandeGlobale)
