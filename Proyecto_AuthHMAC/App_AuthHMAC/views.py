from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Usuario
from .utils import generate_salt, hash_password, generate_hmac, verify_hmac
from .forms import RegistroForm, LoginForm

def logout_view(request):
    request.session.flush()  # Elimina todos los datos de la sesión
    return redirect('login')


def registro_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            if Usuario.objects.filter(username=username).exists():
                messages.error(request, 'El usuario ya existe.')
                return render(request, 'registro.html', {'form': form})

            salt = generate_salt()
            password_hash = hash_password(password, salt)

            Usuario.objects.create(username=username, salt=salt, password_hash=password_hash)
            messages.success(request, 'Registro exitoso. Ahora puedes iniciar sesión.')
            return redirect('login')
    else:
        form = RegistroForm()

    return render(request, 'registro.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            hmac_received = form.cleaned_data['hmac']

            try:
                usuario = Usuario.objects.get(username=username)
            except Usuario.DoesNotExist:
                messages.error(request, 'Usuario no encontrado.')
                return render(request, 'login.html', {'form': form})

            if not verify_hmac(username, password, hmac_received):
                messages.error(request, 'HMAC inválido. El mensaje fue alterado o la clave no es válida.')
                return render(request, 'login.html', {'form': form})

            password_hash = hash_password(password, usuario.salt)
            if password_hash != usuario.password_hash:
                messages.error(request, 'Contraseña incorrecta.')
                return render(request, 'login.html', {'form': form})

            request.session['usuario_id'] = usuario.id
            request.session['password_plain'] = password
            request.session['hmac_received'] = hmac_received

            messages.success(request, 'Inicio de sesión exitoso.')
            return redirect('dashboard')
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})


def dashboard_view(request):
    usuario_id = request.session.get('usuario_id')
    if not usuario_id:
        messages.error(request, 'Debes iniciar sesión primero.')
        return redirect('login')

    usuario = Usuario.objects.get(id=usuario_id)
    password_plain = request.session.get('password_plain')
    hmac_received = request.session.get('hmac_received')

    primera_vez = not (usuario.previous_salt and usuario.previous_hash)

    if usuario.salt and usuario.password_hash:
        usuario.previous_salt = usuario.salt
        usuario.previous_hash = usuario.password_hash

    new_salt = generate_salt()
    new_hash = hash_password(password_plain, new_salt)

    usuario.salt = new_salt
    usuario.password_hash = new_hash
    usuario.save()

    hmac_generated = generate_hmac(usuario.username, password_plain)

    contexto = {
        'user': usuario,
        'password_plain': password_plain,
        'hmac_received': hmac_received,
        'hmac_generated': hmac_generated,
        'previous_salt': usuario.previous_salt if not primera_vez else None,
        'new_salt': new_salt,
        'previous_hash': usuario.previous_hash if not primera_vez else None,
        'new_hash': new_hash,
        'show_previous': not primera_vez,
    }

    return render(request, 'dashboard.html', contexto)



