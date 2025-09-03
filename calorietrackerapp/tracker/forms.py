from django import forms
from .models import Food, Consume

class ConsumeForm(forms.ModelForm):
    food_consumed = forms.ModelChoiceField(
        queryset=Food.objects.all(),
        label="Выберите пищу",
        empty_label="--- Выберите продукт ---"
    )

    class Meta:
        model = Consume
        fields = ['food_consumed']