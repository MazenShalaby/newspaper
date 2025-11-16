from django.views.generic.edit import CreateView, UpdateView
from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import CustomUser
from django.urls import reverse_lazy

# Create your views here.


class SignUpView(CreateView):
    
    form_class = CustomUserCreationForm
    model = CustomUser
    template_name = "registration/signup.html"
    success_url = reverse_lazy("login")
    
    def form_valid(self, form):
        
        self.user = form.save(commit=False)
        
        if "profile_picture" in self.request.FILES:
            self.user.profile_picture = self.request.FILES['profile_picture']
        self.user.save()
        
        return super().form_valid(form) 
    
####################################################################################################

class EditProfile(UpdateView):

    form_class = CustomUserChangeForm
    model = CustomUser
    template_name = "registration/edit_profile.html"
    success_url = reverse_lazy("home")
    
    def get_object(self, queryset=None):

        return self.request.user
    
    def form_valid(self, form):
        
        self.user = form.save(commit=False) 
        
        if "profile_picture" in self.request.FILES:
            self.user.profile_picture = self.request.FILES['profile_picture']
            
        self.user.save()
        
        return super().form_valid(form)
