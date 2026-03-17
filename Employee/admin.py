from django.contrib import admin
from .models import Dept, Emp, Proj, ProjAss

admin.site.register(Dept)
admin.site.register(Emp)
admin.site.register(Proj)
admin.site.register(ProjAss)