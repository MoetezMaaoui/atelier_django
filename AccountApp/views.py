from django.http import HttpResponse, Http404
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import DeleteView, ListView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Patient, Speciality
from django.contrib.auth.decorators import login_required

# ===== Étapes 4 et 6 : première View, puis avec paramètre =====
def Home(request, name):
    return HttpResponse(f'Hello, {name}!')


# ===== Étape 7B : liste des spécialités (FBV) =====
# (remplacée par ListSpecialtyView à l'étape 10)
def ListSpecialties(request):
    specialties = Speciality.objects.all()
    return render(
        request, 'accounts/list_specialty.html',
        {'specialties': specialties}
    )


# ===== Étape 8A : détails d'une spécialité (FBV) =====
def DetailsSpecialty(request, id):
    try:
        specialty = Speciality.objects.get(pk=id)
    except Speciality.DoesNotExist:
        raise Http404('Spécialité inexistante')
    return render(
        request, 'accounts/details_specialty.html',
        {'specialty': specialty}
    )


# ===== Étape 10 : ListView (CBV) =====
@login_required

class ListSpecialtyView(LoginRequiredMixin, ListView):
    model = Speciality
    template_name = 'accounts/list_specialty.html'
    context_object_name = 'specialties'


# ===== Étape 11 : CreateView (CBV) =====
@login_required

class AddSpecialtyView(LoginRequiredMixin, CreateView):
    model = Speciality
    template_name = 'accounts/form.html'
    fields = ['name']
    success_url = reverse_lazy('listSpecialties')

@login_required

class UpdateSpecialtyView(LoginRequiredMixin, UpdateView):
    model = Speciality
    template_name = 'accounts/form.html'
    fields = ['name']
    success_url = reverse_lazy('listSpecialties')

@login_required

class DeliteSpecialtyView(LoginRequiredMixin, DeleteView):
    model = Speciality
    template_name = 'accounts/confirm_delete.html'
    success_url = reverse_lazy('listSpecialties')

