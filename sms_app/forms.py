import re
from django import forms

class SMSForm(forms.Form):
    phone = forms.CharField(label="Recipient phone number", max_length=20)
    message = forms.CharField(widget=forms.Textarea, max_length=160)

    def clean_phone(self):
        phone = self.cleaned_data["phone"].replace(" ", "").replace("-", "")
        if not re.fullmatch(r"(\+63|0)9[0-9]{9}", phone):
            raise forms.ValidationError("Use 09XXXXXXXXX or +639XXXXXXXXX.")
        return "+63" + phone[-10:]