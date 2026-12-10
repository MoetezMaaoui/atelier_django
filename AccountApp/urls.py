from django.urls import path
from django.contrib.auth.views import (LoginView, LogoutView)
from .views import (
    DeliteSpecialtyView,
    Home,
    DetailsSpecialty,
    ListSpecialtyView,
    AddSpecialtyView,
    UpdateSpecialtyView,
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
    path('specialties/update/<int:pk>/', UpdateSpecialtyView.as_view(), name='updateSpeciality'),
    path('specialties/<int:pk>/delete/', DeliteSpecialtyView.as_view(), name='deleteSpeciality'),


    # Étape 8B
    path('specialties/<int:id>/', DetailsSpecialty, name='detailsSpecialty'),


    path('login/', LoginView.as_view(template_name='accounts/login_form.html'),name='login'),
    path('logout/', LogoutView.as_view(),name='logout'),
]
