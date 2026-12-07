from django.db import models

class pmodel(models.Model):
    bid = models.IntegerField(max_length=10)
    itemname = models.CharField(max_length=60)
    category = models.CharField(max_length=50)
    img = models.FileField(upload_to='uploads')
    description = models.CharField(max_length=50)
    startamount = models.CharField(max_length=20)
    date = models.CharField(max_length=10)
    rqid = models.CharField(max_length=10)
    status = models.CharField(max_length=50)
    state = models.CharField(max_length=10)
    class Meta:
        db_table = "addauction"
        
class pmodel2(models.Model):
    bid = models.IntegerField(max_length=10)
    itemname = models.CharField(max_length=60)
    category = models.CharField(max_length=50)
    img = models.FileField(upload_to='uploads')
    description = models.CharField(max_length=50)
    startamount = models.CharField(max_length=20)
    date = models.CharField(max_length=10)
    rqid = models.CharField(max_length=10)
    status = models.CharField(max_length=50)
    state = models.CharField(max_length=10)
    class Meta:
        db_table = "addauction"
        
class pmodel1(models.Model):
    epid = models.IntegerField(max_length=11)
    epname = models.CharField(max_length=50)
    ecategory = models.CharField(max_length=50)
    epdesc = models.CharField(max_length=50)
    epimg =models.FileField(upload_to='uploads')
    eprate = models.CharField(max_length=11)
    uid = models.CharField(max_length=11)
    estatus = models.CharField(max_length=20)
    bid = models.CharField(max_length=11)
    class Meta:
        db_table = "exchproduct"
