from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import PasswordChangeForm

from .models import Profile


User = get_user_model()


class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    password_confirm = forms.CharField(widget=forms.PasswordInput, label="Confirm password")

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def clean(self):
        cleaned = super().clean()
        password = cleaned.get("password")
        password_confirm = cleaned.get("password_confirm")
        if password and password_confirm and password != password_confirm:
            self.add_error("password_confirm", "Passwords do not match.")
        return cleaned


class ProfileForm(forms.Form):
    first_name = forms.CharField(max_length=150, required=False)
    last_name = forms.CharField(max_length=150, required=False)
    email = forms.EmailField(required=False)
    contact_number = forms.CharField(max_length=20, required=False)
    job_title = forms.CharField(max_length=100, required=False)
    department = forms.CharField(max_length=100, required=False)
    location = forms.CharField(max_length=100, required=False)
    photo = forms.ImageField(required=False)

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user")
        super().__init__(*args, **kwargs)

        # Initialise with existing data
        self.initial.setdefault("first_name", self.user.first_name)
        self.initial.setdefault("last_name", self.user.last_name)
        self.initial.setdefault("email", self.user.email)

        profile: Profile
        profile, _ = Profile.objects.get_or_create(user=self.user)
        self.initial.setdefault("contact_number", profile.contact_number)
        self.initial.setdefault("job_title", profile.job_title)
        self.initial.setdefault("department", profile.department)
        self.initial.setdefault("location", profile.location)

    def save(self):
        data = self.cleaned_data
        self.user.first_name = data.get("first_name", "")
        self.user.last_name = data.get("last_name", "")
        self.user.email = data.get("email", "")
        self.user.save()

        profile, _ = Profile.objects.get_or_create(user=self.user)
        profile.contact_number = data.get("contact_number", "")
        profile.job_title = data.get("job_title", "")
        profile.department = data.get("department", "")
        profile.location = data.get("location", "")
        photo = data.get("photo")
        if photo:
            profile.photo = photo
        profile.save()
        return profile


class UserPasswordChangeForm(PasswordChangeForm):
    pass

