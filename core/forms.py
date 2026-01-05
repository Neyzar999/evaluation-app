from django import forms
from .models import Evaluation

class EvaluationForm(forms.ModelForm):
    class Meta:
        model = Evaluation
        fields = '__all__'
        
        # --- ADD THIS SECTION ---
        labels = {
            'showcase_name': 'Presentation Name',
        }
        # ------------------------

        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'border p-2 w-full rounded'}),
            'comments': forms.Textarea(attrs={'class': 'border p-2 w-full rounded', 'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            if 'class' not in self.fields[field].widget.attrs:
                self.fields[field].widget.attrs['class'] = 'border p-2 w-full rounded'