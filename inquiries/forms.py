import re

from django import forms
from django.utils import timezone

from .models import ContactMessage

PHONE_RE = re.compile(r"^\+?[0-9][0-9 .\-()]{7,19}$")


class ContactMessageForm(forms.ModelForm):
    # Champ piège anti-spam : invisible pour un humain, rempli par les robots.
    website = forms.CharField(required=False, widget=forms.TextInput(
        attrs={"tabindex": "-1", "autocomplete": "off"}))

    class Meta:
        model = ContactMessage
        fields = ["last_name", "first_name", "phone", "email", "pickup_address",
                  "delivery_address", "delivery_date", "prestation", "message"]
        widgets = {
            "last_name": forms.TextInput(attrs={"placeholder": "Nom", "autocomplete": "family-name"}),
            "first_name": forms.TextInput(attrs={"placeholder": "Prénom", "autocomplete": "given-name"}),
            "phone": forms.TextInput(attrs={"placeholder": "Téléphone (ex. 06 12 34 56 78)",
                                            "type": "tel", "autocomplete": "tel"}),
            "email": forms.EmailInput(attrs={"placeholder": "Adresse e-mail (ex. nom@exemple.fr)",
                                             "autocomplete": "email"}),
            "pickup_address": forms.TextInput(attrs={"placeholder": "Adresse d'enlèvement (n°, rue, code postal, ville)"}),
            "delivery_address": forms.TextInput(attrs={"placeholder": "Adresse de livraison (n°, rue, code postal, ville)"}),
            "delivery_date": forms.DateInput(format="%d/%m/%Y", attrs={
                "placeholder": "Date de livraison (jj/mm/aaaa)", "type": "text", "data-date-field": "1"}),
            "message": forms.Textarea(attrs={
                "rows": 5, "placeholder": "Votre message : nature de la marchandise, poids, volume, horaires souhaités…"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["delivery_date"].input_formats = ["%d/%m/%Y", "%Y-%m-%d"]
        self.fields["prestation"].empty_label = "Prestation souhaitée (facultatif)"
        for name, field in self.fields.items():
            if name == "prestation":
                field.widget.attrs["class"] = "form-select"
            elif name != "website":
                field.widget.attrs["class"] = "form-control"
        self.fields["website"].label = "Ne pas remplir"
        self.fields["email"].error_messages["invalid"] = "Saisissez une adresse e-mail valide."
        self.fields["delivery_date"].error_messages["invalid"] = "Saisissez une date valide (jj/mm/aaaa)."
        for name in ("last_name", "first_name", "phone", "email", "pickup_address",
                     "delivery_address", "delivery_date"):
            self.fields[name].error_messages["required"] = "Ce champ est obligatoire."

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if not PHONE_RE.match(phone):
            raise forms.ValidationError("Saisissez un numéro de téléphone valide.")
        return phone

    def clean_delivery_date(self):
        date = self.cleaned_data["delivery_date"]
        if date < timezone.localdate():
            raise forms.ValidationError("La date de livraison ne peut pas être dans le passé.")
        return date

    def clean_website(self):
        if self.cleaned_data.get("website"):
            raise forms.ValidationError("Spam détecté.")
        return ""
