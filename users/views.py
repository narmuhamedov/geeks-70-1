from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

from users.models import CustomUser
from users.forms import CustomRegisterForm, CustomAuthForm

from django.views import generic

#для авторизации логика на CBV
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin


class RegisterView(generic.CreateView):
    template_name = 'register.html'
    form_class = CustomRegisterForm
    success_url = '/login/'

    def form_valid(self, form):
        return super(RegisterView, self).form_valid(form=form)
    

# def register_view(request):
#     if request.method == "POST":
#         form_user =  CustomRegisterForm(request.POST, request.FILES)
#         if form_user.is_valid():
#             form_user.save()
#             return redirect('/login/')
#     else:
#         form_user = CustomRegisterForm()
#     return render(request, 'register.html', {'form': form_user})


class AuthLoginView(LoginView):
    template_name = 'login.html'
    form_class = CustomAuthForm

    def get_success_url(self):
        return reverse_lazy('profile')



# def auth_login_view(request):
#     if request.method == "POST":
#         form_user = CustomAuthForm(data=request.POST)
#         if form_user.is_valid():
#             user = form_user.get_user()
#             login(request, user)
#             return redirect('/profile/')
#     else:
#         form_user = CustomAuthForm()
#     return render(request, 'login.html', {'form': form_user})


class AuthLogoutView(LogoutView):
    next_page = '/login/'


# def auth_logout_view(request):
#     logout(request)
#     return redirect('/login/')


class ProfileView(LoginRequiredMixin, generic.DetailView):
    model = CustomUser
    template_name = 'profile.html'
    context_object_name = 'user'
    login_url = '/login/'

    def get_object(self, queryset = None):
        return self.request.user
    
    

# def profile_view(request):
#     if not request.user.is_authenticated:
#         return('/login/')

#     user = CustomUser.objects.get(id=request.user.id)
#     return render(request, 'profile.html', {'user': user})