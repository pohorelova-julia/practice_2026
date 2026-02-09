from django.shortcuts import render, redirect, get_object_or_404
from .models import ClientServer
from django import forms
from django.contrib.auth.decorators import login_required

# Форма для створення/редагування серверів
class ServerForm(forms.ModelForm):
    class Meta:
        model = ClientServer
        fields = ["name", "ip_address", "status"]

# Головна сторінка → просто перенаправляє на login
def home(request):
    return render(request, "servers/home.html")

# Панель адміністратора (Dashboard) → доступ лише після входу
@login_required
def admin_dashboard(request):
    servers = ClientServer.objects.all()
    total = servers.count()
    running = servers.filter(status="running").count()
    stopped = servers.filter(status="stopped").count()
    context = {
        "total": total,
        "running": running,
        "stopped": stopped,
        "servers": servers,
    }
    return render(request, "servers/admin_dashboard.html", context)

# Список серверів
@login_required
def server_list(request):
    servers = ClientServer.objects.all()
    return render(request, "servers/server_list.html", {"servers": servers})

# Створення сервера
@login_required
def server_create(request):
    if request.method == "POST":
        form = ServerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("server_list")
    else:
        form = ServerForm()
    return render(request, "servers/server_form.html", {"form": form})

# Оновлення сервера
@login_required
def server_update(request, pk):
    server = get_object_or_404(ClientServer, pk=pk)
    if request.method == "POST":
        form = ServerForm(request.POST, instance=server)
        if form.is_valid():
            form.save()
            return redirect("server_list")
    else:
        form = ServerForm(instance=server)
    return render(request, "servers/server_form.html", {"form": form})

# Видалення сервера
@login_required
def server_delete(request, pk):
    server = get_object_or_404(ClientServer, pk=pk)
    server.delete()
    return redirect("server_list")
