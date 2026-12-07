from django import forms
from django.forms import CharField
from auctionapp.models import pmodel
from auctionapp.models import pmodel2
from auctionapp.models import pmodel1

# ----------------------------------------------user registration-------------------------------------------------------------------------------------------------------------------			 
class pform(forms.Form):
	itemname = forms.CharField(max_length=60)
	img = forms.FileField()
	class Meta:
		model = pmodel
		fields = ['bid','itemname','category','img','description','startamount','date','rqid','status','state']
        
class pform1(forms.Form):
	epname = forms.CharField(max_length=50)
	epimg = forms.FileField()
	class Meta:
		model = pmodel1
		fields = ['epid','epname','ecategory','epdesc','epimg','eprate','uid','estatus','bid']

class pform2(forms.Form):
	itemname = forms.CharField(max_length=60)
	img = forms.FileField()
	class Meta:
		model = pmodel2
		fields = ['bid','itemname','category','img','description','startamount','date','rqid','status','state']
        