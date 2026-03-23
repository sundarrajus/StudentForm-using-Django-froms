from django import forms
g=[('male','male'),('female','female')]
c=[('python','python'),('java','java'),('sql','sql'),('web','web'),('django','django')]

class studentform(forms.Form):
    name=forms.CharField()
    age=forms.IntegerField()
    email=forms.EmailField()
    password=forms.CharField(widget=forms.PasswordInput)
    gender=forms.ChoiceField(choices=g,widget=forms.RadioSelect)
    courses=forms.MultipleChoiceField(choices=c,widget=forms.CheckboxSelectMultiple)


