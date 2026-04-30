from django import forms
from django.core import validators


class FormArticle(forms.Form):

    title = forms.CharField(
        label = "Titulo",
        max_length=40,
        required=True,
        widget=forms.TextInput(
            attrs={
                'placeholder' : 'Mete un titulo ps',
                'class' : 'titulo_forms_article'
            }
        ),
        validators=[
            validators.MinLengthValidator(4,'El titulo es demasiado corto'),
            validators.RegexValidator('^[A-Za-z0-9ñ ]*$', 'El titulo esta mal formado','invalided title')
        ]
    )
    content = forms.CharField(
        label = "Contenido",
        required=True,
        widget= forms.Textarea(
            attrs={
                'placeholder' : 'Mete un contenido',
                'class' : 'contenido_forms_article'
            }
        ),
        validators=[
            validators.MaxLengthValidator(50,'has puesto mucho texto')
        ]
    )

    public_options = {
        (1, 'Si'),
        (0, 'No')
    }
    public = forms.TypedChoiceField(
        label = "¿Publicado?",
        choices = public_options
    )