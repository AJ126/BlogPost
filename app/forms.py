from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from . models import Entry



class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ("entry_title","entry_image","entry_text","entry_author")
    entry_title = forms.CharField(widget=forms.TextInput({"placeholder":"title.."}))
    entry_text = forms.CharField(widget=forms.Textarea({"placeholder":"text.."}))
    
    

    def clean_title(self,*args,**kwargs):
        entry_title = self.cleaned_data.get("title")
        qs = Entry.objects.filter(entry_title__iexact=entry_title)
        if qs.exists():
            raise forms.ValidationError("This title already exits.")
        return entry_title



class Registration(UserCreationForm):
    class Meta:
        model = User
        fields = ("username","email","password1","password2")
    username = forms.CharField(widget=forms.TextInput({"placeholder":"Username"}))
    email = forms.EmailField(widget=forms.EmailInput({"placeholder":"email"}))
    password1 = forms.CharField(widget=forms.PasswordInput({"placeholder":"password"}))
    password2 = forms.CharField(widget=forms.PasswordInput({"placeholder":"confirm password"}))

