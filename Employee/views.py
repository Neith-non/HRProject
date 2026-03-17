from django.shortcuts import render
from django.views.generic.detail import SingleObjectMixin
from .models import Dept, Emp, Proj, ProjAss
from .forms import DeptForm, EmpForm, ProjForm, ProjAssForm
from django.urls import reverse_lazy
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)

def emp_list(request):
    emps = Emp.objects.select_related('deptno').all()
    depts = Dept.objects.all()
    return render(request, 'Employee/index.html', {'emps': emps, 'depts': depts})


class DeptListView(ListView):
    model = Dept
    context_object_name = 'depts'

class DeptDetailView(DetailView):
    model = Dept

class DeptCreateView(CreateView):
    model = Dept
    form_class = DeptForm
    success_url = reverse_lazy('dept-list')

class DeptUpdateView(UpdateView):
    model = Dept
    form_class = DeptForm
    success_url = reverse_lazy('dept-list')

class DeptDeleteView(DeleteView):
    model = Dept
    success_url = reverse_lazy('dept-list')


class EmpListView(ListView):
    model = Emp
    context_object_name = 'emps'

class EmpDetailView(DetailView):
    model = Emp

class EmpCreateView(CreateView):
    model = Emp
    form_class = EmpForm
    success_url = reverse_lazy('emp-list')

class EmpUpdateView(UpdateView):
    model = Emp
    form_class = EmpForm
    success_url = reverse_lazy('emp-list')

class EmpDeleteView(DeleteView):
    model = Emp
    success_url = reverse_lazy('emp-list')




class ProjListView(ListView):
    model = Proj
    context_object_name = 'projs'

class ProjDetailView(DetailView):
    model = Proj

class ProjCreateView(CreateView):
    model = Proj
    form_class = ProjForm
    success_url = reverse_lazy('proj-list')

class ProjUpdateView(UpdateView):
    model = Proj
    form_class = ProjForm
    success_url = reverse_lazy('proj-list')

class ProjDeleteView(DeleteView):
    model = Proj
    success_url = reverse_lazy('proj-list')



class ProjAssListView(ListView):
    model = ProjAss
    context_object_name = 'projass'

class ProjAssDetailView(DetailView):
    model = ProjAss

class ProjAssCreateView(CreateView):
    model = ProjAss
    form_class = ProjAssForm
    success_url = reverse_lazy('projass-list')

class ProjAssUpdateView(UpdateView):
    model = ProjAss
    form_class = ProjAssForm
    success_url = reverse_lazy('projass-list')

class ProjAssDeleteView(DeleteView):
    model = ProjAss
    success_url = reverse_lazy('projass-list')