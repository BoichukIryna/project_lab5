from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Client, InsuranceContract
from .forms import ClientForm, InsuranceContractForm
from django import forms

# Create your views here.
# ПЕРЕВІРКА РОЛЕЙ
def is_admin(client_id):
    """Перевіряє, чи є клієнт адміністратором (ID=1 завжди адмін)"""
    try:
        client = Client.objects.get(id=client_id)
        return client.role == 'admin' or client_id == 1
    except Client.DoesNotExist:
        return False
def index(request):
    return render(request, "main/index.html")

def about(request):
    return render(request, "main/about.html")

def contacts(request):
    return render(request, "main/contacts.html")

def calculate(request, age):
    # Проста формула: 200 + вік * 10
    cost = 200 + age * 10
    return render(request, "main/calculate.html", {"age": age, "cost": cost})

# ---- Клієнти( тільки адмін ) ----
def client_list(request):
    """Список усіх клієнтів"""
    # Перевіряємо, чи адмін (ID=1)
    if not is_admin(1):
        return render(request, "main/access_denied.html", {"message": "Доступ заборонено. Тільки для адміністратора."})

    clients = Client.objects.all()
    return render(request, "main/client_list.html", {"clients": clients})


def client_create(request):
    """Додавання нового клієнта"""
    if not is_admin(1):
        return render(request, "main/access_denied.html", {"message": "Доступ заборонено. Тільки для адміністратора."})

    if request.method == "POST":
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('client_list')
    else:
        form = ClientForm()
    return render(request, "main/client_form.html", {"form": form, "title": "Додати клієнта"})


def client_edit(request, id):
    """Редагування клієнта"""
    if not is_admin(1):
        return render(request, "main/access_denied.html", {"message": "Доступ заборонено. Тільки для адміністратора."})

    client = get_object_or_404(Client, id=id)
    if request.method == "POST":
        form = ClientForm(request.POST, instance=client)
        if form.is_valid():
            form.save()
            return redirect('client_list')
    else:
        form = ClientForm(instance=client)
    return render(request, "main/client_form.html", {"form": form, "title": f"Редагувати клієнта: {client.name}"})


def client_delete(request, id):
    """Видалення клієнта"""
    if not is_admin(1):
        return render(request, "main/access_denied.html", {"message": "Доступ заборонено. Тільки для адміністратора."})

    client = get_object_or_404(Client, id=id)
    client.delete()
    return redirect('client_list')

# ---- Договори страхування ----
def contract_list(request, client_id):
    """
    Список договорів:
    - Адмін (ID=1) бачить ВСІ договори
    - Клієнт бачить ТІЛЬКИ СВОЇ договори
    """
    current_client = get_object_or_404(Client, id=client_id)

    if is_admin(client_id):
        # Адмін бачить всі договори
        contracts = InsuranceContract.objects.all()
    else:
        # Клієнт бачить тільки свої договори
        contracts = InsuranceContract.objects.filter(client=current_client)

    return render(request, "main/contract_list.html", {
        "contracts": contracts,
        "current_client": current_client
    })


def contract_create(request, client_id):
    """
    Додавання договору:
    - Адмін може створити для будь-якого клієнта
    - Клієнт може створити тільки для себе
    """
    current_client = get_object_or_404(Client, id=client_id)

    # Перевірка: клієнт не може створити договір для іншого
    if not is_admin(client_id):
        # Якщо не адмін, то тільки для себе (client_id у URL має збігатися)
        pass  # Поле client буде приховане і заповниться автоматично

    if request.method == "POST":
        form = InsuranceContractForm(request.POST)
        if form.is_valid():
            contract = form.save(commit=False)
            if not is_admin(client_id):
                contract.client = current_client
            contract.save()
            return redirect('contract_list', client_id=client_id)
    else:
        if is_admin(client_id):
            form = InsuranceContractForm()
        else:
            form = InsuranceContractForm(initial={'client': current_client})
            form.fields['client'].widget = forms.HiddenInput()

    return render(request, "main/contract_form.html", {
        "form": form,
        "title": "Додати договір",
        "current_client": current_client
    })


def contract_edit(request, id, client_id):
    """
    Редагування договору:
    - Адмін може редагувати будь-який договір
    - Клієнт може редагувати ТІЛЬКИ свій договір
    """
    current_client = get_object_or_404(Client, id=client_id)
    contract = get_object_or_404(InsuranceContract, id=id)

    # Перевірка: клієнт може редагувати тільки свої договори
    if not is_admin(client_id) and contract.client.id != client_id:
        return render(request, "main/access_denied.html", {"message": "Ви можете редагувати тільки свої договори!"})

    if request.method == "POST":
        form = InsuranceContractForm(request.POST, instance=contract)
        if form.is_valid():
            form.save()
            return redirect('contract_list', client_id=client_id)
    else:
        form = InsuranceContractForm(instance=contract)
        if not is_admin(client_id):
            form.fields['client'].widget = forms.HiddenInput()

    return render(request, "main/contract_form.html", {
        "form": form,
        "title": f"Редагувати договір №{contract.id}",
        "current_client": current_client
    })


def contract_delete(request, id, client_id):
    """
    Видалення договору:
    - Адмін може видалити будь-який договір
    - Клієнт може видалити ТІЛЬКИ свій договір
    """
    current_client = get_object_or_404(Client, id=client_id)
    contract = get_object_or_404(InsuranceContract, id=id)

    # Перевірка: клієнт може видаляти тільки свої договори
    if not is_admin(client_id) and contract.client.id != client_id:
        return render(request, "main/access_denied.html", {"message": "Ви можете видаляти тільки свої договори!"})

    contract.delete()
    return redirect('contract_list', client_id=client_id)