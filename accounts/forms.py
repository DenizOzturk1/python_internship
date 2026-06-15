from django.contrib.auth import authenticate

from django import forms

class LoginForm(forms.Form):
    username = forms.CharField(max_length=100, label="Kullanıcı Adı")
    password = forms.CharField(max_length=100, label="Şifre", widget=forms.PasswordInput)

    def clean(self):
        username = self.cleaned_data.get("username")
        password = self.cleaned_data.get("password")
        if username and password:
            user = authenticate(username=username, password=password)
            if not user:
                raise forms.ValidationError("Kullanıcı adı veya şifre yanlış")
        return super(LoginForm, self).clean()
    
class RegisterForm(forms.Form):
    username = forms.CharField(max_length=100, label="Kullanıcı Adı")
    password = forms.CharField(max_length=100, label="Şifre", widget=forms.PasswordInput)
    password2 = forms.CharField(max_length=100, label="Şifre Tekrar", widget=forms.PasswordInput)

    class Meta:
        fields=[
            "username",
            "password",
            "password2",
        ]


    def clean_password2(self):
        password = self.cleaned_data.get("password")
        password2 = self.cleaned_data.get("password2")
        if password and password2 and password != password2:
            raise forms.ValidationError("Şifreler eşleşmiyor.")
        return password2