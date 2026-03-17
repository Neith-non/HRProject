from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit
from django import forms
from .models import Dept, Emp, Proj, ProjAss

class DeptForm(forms.ModelForm):
    class Meta:
        model = Dept
        fields = '__all__'  # deptno, dname, loc
        
    helper = FormHelper()
    helper.add_input(Submit('submit', 'Save', css_class='btn-primary'))

class EmpForm(forms.ModelForm):
    class Meta:
        model = Emp
        fields = '__all__'  # Exclude mgr/comm if desired: fields = ['ename', 'job', 'hiredate', 'sal', 'comm', 'deptno']
        widgets = {
            'hiredate': forms.DateInput(attrs={'type': 'date'}),
        }
        
    helper = FormHelper()
    helper.add_input(Submit('submit', 'Save', css_class='btn-primary'))

class ProjForm(forms.ModelForm):
    class Meta:
        model = Proj
        fields = ['projectid', 'pname', 'pcost', 'pstartdate', 'penddate', 'projlead']
    helper = FormHelper()
    helper.add_input(Submit('submit', 'Save', css_class='btn-primary'))

class ProjAssForm(forms.ModelForm):
    class Meta:
        model = ProjAss
        fields = '__all__'

        widgets = {
            'dateassigned': forms.DateInput(attrs={'type': 'date'}),
        }

    helper = FormHelper()
    helper.add_input(Submit('submit', 'Save', css_class='btn-primary'))