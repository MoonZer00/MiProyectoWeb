from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm # El formulario de registro que ya trae Django
from django.contrib.auth.models import Group # Para poder usar los grupos

def pagina_inicio(request):
    return render(request, 'cuentas/inicio.html')

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save() # Guardamos al usuario en la base de datos
            
            # --- Esto q viene aca seria para la logica de grupos automatica ---
            # Buscamos el grupo "Usuario Normal" (tienes que crearlo en el admin primero)
            grupo, created = Group.objects.get_or_create(name='Usuario Normal')
            user.groups.add(grupo) # Metemos al usuario nuevo en ese grupo
            
            return redirect('inicio') # Lo mandamos al inicio después de registrarse
    else:
        form = UserCreationForm()
    
    return render(request, 'cuentas/registro.html', {'form': form})