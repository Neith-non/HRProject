from django.db import models

class Dept(models.Model):
    deptno = models.IntegerField(primary_key=True)
    dname = models.CharField(max_length=50)
    loc = models.CharField(max_length=100)

    def __str__(self):
        return self.dname  
    class Meta:
        db_table='Dept'

class Emp(models.Model):
    empno = models.IntegerField(primary_key=True)
    ename = models.CharField(max_length=100)
    job = models.CharField(max_length=100)
    mgr = models.IntegerField(null=True, blank=True)
    hiredate = models.DateField()
    sal = models.DecimalField(max_digits=7, decimal_places=2)
    comm = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    deptno = models.ForeignKey(Dept, on_delete=models.CASCADE)

    def __str__(self):
        return self.ename
    class Meta:
        db_table='Emp'

class Proj(models.Model):
    projectid = models.IntegerField(primary_key=True)
    pname = models.CharField(max_length=200)
    projlead = models.ForeignKey(Emp, on_delete=models.CASCADE)
    pcost = models.DecimalField(max_digits=15, decimal_places=2)
    pstartdate = models.DateField()
    penddate = models.DateField()

    def __str__(self):
        return self.pname
    class Meta:
        db_table='Proj'

class ProjAss(models.Model):
    class PaymentMode(models.TextChoices):
        HOURLY = 'HOUR', 'Hourly'
        MONTHLY = 'MONTH', 'Monthly'
        CONTRACTUAL = 'CONT', 'Contractual'
        CONSULTANCY = 'CONS', 'Consultancy'

    id = models.IntegerField(primary_key=True)
    empid = models.ForeignKey(Emp, on_delete=models.CASCADE) 
    projid = models.ForeignKey(Proj, on_delete=models.CASCADE)
    dateassigned = models.DateField()
    role = models.CharField(max_length=100)
    rate = models.DecimalField(max_digits=10, decimal_places=2)

    modeofpayment = models.CharField(
        max_length=15, 
        choices=PaymentMode.choices,
        default=PaymentMode.MONTHLY
    )

    class Meta:
        db_table = 'Proj_Assign'