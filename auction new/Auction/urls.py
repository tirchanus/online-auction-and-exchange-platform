"""Auction URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/1.8/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  url(r'^$', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  url(r'^$', Home.as_view(), name='home')
Including another URLconf
    1. Add a URL to urlpatterns:  url(r'^blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls import include,url,patterns
from django.contrib import admin
from auctionapp.views import *

from django.conf.urls import include, url
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.views.generic import TemplateView
from django.conf.urls.static import static

urlpatterns = [
    url(r'^admin/', include(admin.site.urls)),
    url(r'^$',index,name="index"),
	url(r'^index/$',index, name="index"),
	url(r'^regload/$',regload, name="regload"),
	url(r'^bank/$',bank, name="bank"),
	url(r'^bankhome/$',bankhome, name="bankhome"),
	url(r'^regaction/$',regaction, name="regaction"),
	url(r'^bankaction/$',bankaction, name="bankaction"),
	url(r'^searchlogin/$',searchlogin, name="searchlogin"),
	url(r'^fpass/$',fpass, name="fpass"),
	url(r'^fpassaction/$',fpassaction, name="fpassaction"),

	url(r'^adminhome/$',adminhome, name="adminhome"),
	url(r'^viewusers/$',viewusers, name="viewusers"),
	url(r'^viewbank/$',viewbank, name="viewbank"),
	url(r'^userapprove/$',userapprove, name="userapprove"),
	url(r'^bankapprove/$',bankapprove, name="bankapprove"),
	url(r'^addcategory/$',addcategory, name="addcategory"),
	url(r'^deleteuser/$',deleteuser, name="deleteuser"),
	url(r'^addacuctionitem/$',addacuctionitem, name="addacuctionitem"),
	url(r'^addaction/$',addaction, name="addaction"),
	url(r'^test/$',test, name="test"),
	url(r'^viewauctions/$',viewauctions, name="viewauctions"),
	url(r'^adminfeedback/$',adminfeedback, name="adminfeedback"),
	url(r'^deletecategory/$',deletecategory, name="deletecategory"),
	url(r'^auctiondetails/$',auctiondetails, name="auctiondetails"),
	url(r'^cataction/$',cataction, name="cataction"),
	url(r'^vauction/$',vauction, name="vauction"),
	url(r'^vauctions/$',vauctions, name="vauctions"),
	
	url(r'^acceptexchg/$',acceptexchg, name="acceptexchg"),
	url(r'^rejectexchg/$',rejectexchg, name="rejectexchg"),

	url(r'^payment/$',payment, name="payment"),
	url(r'^payact/$',payact, name="payact"),
	
	url(r'^userhome/$',userhome, name="userhome"),
	url(r'^profileupdate/$',profileupdate, name="profileupdate"),
	url(r'^proupaction/$',proupaction, name="proupaction"),
	url(r'^sell/$',sell, name="sell"),
	url(r'^feedback/$',feedback, name="feedback"),
	url(r'^userfeeact/$',userfeeact, name="userfeeact"),
	url(r'^biddingdetails/$',biddingdetails, name="biddingdetails"),
	url(r'^myitems/$',myitems, name="myitems"),
	url(r'^bidAction1/$',bidAction1, name="bidAction1"),
	url(r'^addexchange/$',addexchange, name="addexchange"),
	url(r'^exchg/$',exchg, name="exchg"),
	url(r'^exchgact/$',exchgact, name="exchgact"),
	
	url(r'^sellaction/$',sellaction, name="sellaction"),
	
	url(r'^men/$',men, name="men"),
	url(r'^delveh/$',delveh, name="delveh"),
	url(r'^pdt_dtl/$',pdt_dtl, name="pdt_dtl"),
	url(r'^cart/$',cart, name="cart"),
	url(r'^checkout/$',checkout, name="checkout"),
	url(r'^order_complete/$',order_complete, name="order_complete"),
	url(r'^addtowishlist/$',addtowishlist, name="addtowishlist"),
	
	
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
urlpatterns += staticfiles_urlpatterns()
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += staticfiles_urlpatterns()

