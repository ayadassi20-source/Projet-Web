from django import forms



class AppointmentForm (forms.ModelForm):
    class Meta:
        model=Appointement
        fields = ['appointement_date','reason']
        labels = { 
            'appointement_date': 'Date du rdv',
            'reason': 'Raison/Motif'
        }
        widgets ={
            'appointement_date' : forms.DateTimeInput(
                attrs={ 'type': 'date'},
                format ="%Y-%m-%d"
            ),
            'reason':forms.Textarea(attrs={"rows":3})

        }