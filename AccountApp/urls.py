from django.urls import path
from .views import (
    Home,
    DetailsSpecialty,
    ListSpecialtyView,
    AddSpecialtyView,
)
# Version FBV de la liste (étape 7B) : from .views import ListSpecialties

urlpatterns = [
    # Étapes 5 et 6
    path('home/<str:name>/', Home, name='home'),

    # Étape 7B (FBV) - à utiliser à la place de la ligne CBV ci-dessous :
    # path('specialties/', ListSpecialties, name='listSpecialties'),

    # Étape 10 (CBV)
    path('specialties/', ListSpecialtyView.as_view(), name='listSpecialties'),

    # Étape 11 (CBV) - mettre AVANT <int:id> n'est pas obligatoire ici
    path('specialties/create/', AddSpecialtyView.as_view(), name='createSpecialty'),

    # Étape 8B
    path('specialties/<int:id>/', DetailsSpecialty, name='detailsSpecialty'),
]
