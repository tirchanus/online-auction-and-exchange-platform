from django.shortcuts import render
from django.db import connection
from django.http import HttpResponse
from datetime import *
from auctionapp.forms import pform
from auctionapp.forms import pform1
from auctionapp.models import pmodel
from auctionapp.models import pmodel2
from auctionapp.models import pmodel1
from  datetime import date 
from datetime import datetime
now = date.today()
today1=date.today()
import datetime
today_date = datetime.date.today()
today = today_date.strftime("%Y-%m-%d")

from django.views.decorators.csrf import csrf_exempt
@csrf_exempt
def somathing():
   return something
   
# Create your views here.
def index(request):
	try:
		del request.session['uid']
		del request.session['utype']
	except:
		pass
	return render(request,'index.html')
	
def regload(request):
	return render(request,'register.html')


def regaction(request):
	cur=connection.cursor()
	n=request.GET['name']
	adr=request.GET['address']
	city=request.GET['city']
	ph=request.GET['ph']
	pin=request.GET['pin']
	email=request.GET['mail']
	district=request.GET['district']
	passwd=request.GET['psswd']
	re=request.GET['re']
	
	sql="insert into user (name,address,city,district,pincode,phno,email)values('%s','%s','%s','%s','%s','%s','%s')"%(n,adr,city,district,pin,ph,email)
	cur.execute(sql)
	sql1="select max(rid) from user"
	cur.execute(sql1)
	result=cur.fetchall()
	for row in result:
		id=row[0]
        sql2="insert into login(uid,username,password,usertype,state)values('%s','%s','%s','%s','%s')"%(id,email,passwd,'user','false')
        cur.execute(sql2)
	#return HttpResponse(sql2)
	h="<script>alert('success');window.location='/regload/';</script>"
	return HttpResponse(h)

def bank(request):
	return render(request,'bank.html')


def bankaction(request):
	cur=connection.cursor()
	n=request.GET['name']
	adr=request.GET['address']
	city=request.GET['city']
	ph=request.GET['ph']
	pin=request.GET['pin']
	email=request.GET['mail']
	district=request.GET['district']
	passwd=request.GET['psswd']
	re=request.GET['re']
	
	sql="insert into bank (name,address,city,district,pincode,phno,email,regno)values('%s','%s','%s','%s','%s','%s','%s','%s')"%(n,adr,city,district,pin,ph,email,re)
	cur.execute(sql)
	sql1="select max(rid) from bank"
	cur.execute(sql1)
	result=cur.fetchall()
	for row in result:
		id=row[0]
        sql2="insert into login(uid,username,password,usertype,state)values('%s','%s','%s','%s','%s')"%(id,email,passwd,'bank','false')
        cur.execute(sql2)
	#return HttpResponse(sql2)
	h="<script>alert('success');window.location='/bank/';</script>"
	return HttpResponse(h)

def searchlogin(request):
	cursor=connection.cursor()
	p=request.GET['t1']
	q=request.GET['t2']
	sql2="select* from login where username='%s' and password='%s' and state='true'"%(p,q)
	print sql2
	cursor.execute(sql2)
	result=cursor.fetchall()
	if(cursor.rowcount)>0:
		sql3="select* from login where username='%s' and password='%s' and state='true'"%(p,q)
		cursor.execute(sql3)
		result1=cursor.fetchall()
		for row1 in result1:
			request.session['uid']=row1[0]
			request.session['username']=row1[1]
			request.session['upass']=row1[2] 
			request.session['utype']=row1[3]
			print request.session['utype']
		if(request.session['utype']=="admin"):
			return render(request,'adminhome.html')
		elif(request.session['utype']=="user"):
			return render(request,'userhome.html')
		elif(request.session['utype']=="bank"):
			return render(request,'bankhome.html')
		else:
			return render(request,'index.html')
	else:
		msg="<script>alert('inavlid password and user name');window.location='/regload/':</script>"
		return HttpResponse(msg)

def fpass(request):
    return render(request,'fpass.html')

def fpassaction(request):
	db=connection.cursor()
	db1=connection.cursor()
	un=request.GET['t1']
	up=request.GET['t2']
	sql="select * from bank where email='%s' and phno='%s'"%(un,up)
	db.execute(sql)
	if(db.rowcount>0):
	    sql01="select * from login where username='%s' and usertype='bank'"%(un)
	    db.execute(sql01)
	    rs=db.fetchall()
	    for row in rs:
			if row[4]=="true":
				msg="<script>alert('Your Password is"+ row[2]+" ');window.location='/regload/';</script>"
				return HttpResponse(msg)
			else:
				msg="<script>alert('your login is blocked by admin');window.location='/regload/';</script>"
	else:
		sql1="select * from user where email='%s' and phno='%s'"%(un,up)
		print sql1
		db1.execute(sql1)
		print (db1.rowcount>0)
		if(db1.rowcount>0):
			sql11="select * from login where username='%s' and usertype='user'"%(un)
			print sql11
			db1.execute(sql11)
	    	rs1=db1.fetchall()
	    	for row in rs1:
				msg="<script>alert('Your Password is"+ row[2] +" ');window.location='/regload/';</script>"
				return HttpResponse(msg)
		else:
			msg="<script>alert('No account with this email id and phone no');window.location='/regload/';</script>"
	return HttpResponse(msg)

def bidAction1(request):
	cur=connection.cursor()
	cur2=connection.cursor()
	i=request.POST['bprice']  
	bid=request.POST['bid']
	bidpid=request.POST['bidpid']
	cur1=connection.cursor()
	uid=request.session['uid']
	s="select * from user where rid='%s'"%(uid)
	cur1.execute(s)
	result=cur1.fetchall()
	for row in result:
	    w={'uid':row[0],'name':row[1],'address':row[2],'city':row[3],'district':row[4],'pincode':row[5],'phno':row[6],'email':row[7]}
	    email=row[7]
	sql="insert into bidding(bidid,bidpid,bidamount,email,uid) values('%s','%s','%s','%s','%s')"%(bid,bidpid,i,email,uid)
	cur.execute(sql)
	s2="select uid,bidamount,bidid from bidding where bidamount=(select max(bidamount) from bidding where bidid='%s')"%(bid)
	print s2
	cur2.execute(s2)
	result2=cur2.fetchall()
	for rw in result2:
		cur.execute("select * from biditem where bidno=%s"%(bid))
		if(cur.rowcount>0):
			cur.execute("update biditem set bidto=%s,amount=%s where bidno=%s"%(rw[0],rw[1],bid))
		else:	
			cur2.execute("insert into biditem(bidno,bidto,amount) values('%s','%s','%s')"%(bid,rw[0],rw[1]))
    
	h="<script>alert('success');window.location='/myitems/';</script>"
	return HttpResponse(h)

def cataction(request):
	cur=connection.cursor()
	nm=request.GET['t2']
	
	sql="insert into addcategory(category) values('%s')"%(nm)
	cur.execute(sql)
	h="<script>alert('success');window.location='/addcategory/';</script>"
	return HttpResponse(h)

def userfeeact(request):
	cur=connection.cursor()
	nm=request.GET['description']
	
	sql="insert into feedback(description) values('%s')"%(nm)
	cur.execute(sql)
	h="<script>alert('success');window.location='/userhome/';</script>"
	return HttpResponse(h)

def adminhome(request):
	return render(request,'adminhome.html')
    
def userhome(request):
	return render(request,'userhome.html')

    
def bankhome(request):
	return render(request,'bankhome.html')
def feedback(request):
	return render(request,'feedback.html')

def profileupdate(request):
	cur=connection.cursor()
	list=[]
	uid=request.session['uid']
	s="select * from user where rid='%s'"%(uid)
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
	    w={'uid':row[0],'name':row[1],'address':row[2],'city':row[3],'district':row[4],'pincode':row[5],'phno':row[6],'email':row[7]}
	    list.append(w)
	return render(request,'profileupdate.html',{'list':list})

def viewusers(request):
	cur=connection.cursor()
	list=[]
	list1=[]
	s="select * from user join login where state='false' and user.email=login.username"
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
	    w={'uid':row[0],'name':row[1],'address':row[2],'city':row[3],'district':row[4],'pincode':row[5],'phno':row[6],'email':row[7]}
	    list.append(w)
	s="select * from user join login where state='true' and user.email=login.username"
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
	    w={'uid':row[0],'name':row[1],'address':row[2],'city':row[3],'district':row[4],'pincode':row[5],'phno':row[6],'email':row[7]}
	    list1.append(w)
	return render(request,'viewusers.html',{'list':list,'list1':list1})

def viewbank(request):
	cur=connection.cursor()
	list=[]
	list1=[]
	s="select * from bank join login where state='false' and bank.email=login.username"
	print s
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
	    w={'uid':row[0],'name':row[1],'address':row[2],'city':row[3],'district':row[4],'pincode':row[5],'phno':row[6],'email':row[7],'regno':row[8]}
	    list.append(w)
	s="select * from bank join login where state='true' and bank.email=login.username"
	print s
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
	    w={'uid':row[0],'name':row[1],'address':row[2],'city':row[3],'district':row[4],'pincode':row[5],'phno':row[6],'email':row[7],'regno':row[8]}
	    list1.append(w)
	return render(request,'viewbank.html',{'list':list,'list1':list1})

def addcategory(request):
	cur=connection.cursor()
	list=[]
	s="select * from addcategory"
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
	    w={'id':row[0],'category':row[1]}
	    list.append(w)
	return render(request,'addcategory.html',{'list':list})

def addacuctionitem(request):
	cur=connection.cursor()
	list=[]
	s="select category from addcategory"
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
	    w={'category':row[0]}
	    list.append(w)
	return render(request,'addacuctionitem.html',{'list':list})

def acceptexchg(request):
    cursor=connection.cursor()
    id=request.GET['id']
    sql="update exchproduct set estatus='approved' where epid='%s'"%(id)
    cursor.execute(sql)
    h="<script>alert('Exchange Approved');window.location='/exchangereqadm/';</script>"
    return HttpResponse(h)

def rejectexchg(request):
    cursor=connection.cursor()
    id=request.GET['id']
    sql="update exchproduct set estatus='rejected' where epid='%s'"%(id)
    cursor.execute(sql)
    h="<script>alert('Exchange Rejected');window.location='/exchangereqadm/';</script>"
    return HttpResponse(h)

def userapprove(request):
    cursor=connection.cursor()
    id=request.GET['id']
    sql="update login set state='true' where uid='%s' and usertype='user'"%(id)
    cursor.execute(sql)
    h="<script>alert('success');window.location='/viewusers/';</script>"
    return HttpResponse(h)

def bankapprove(request):
    cursor=connection.cursor()
    id=request.GET['id']
    sql="update login set state='true' where uid='%s' and usertype='bank'"%(id)
    cursor.execute(sql)
    h="<script>alert('success');window.location='/viewusers/';</script>"
    return HttpResponse(h)
	
def proupaction(request):
	cursor=connection.cursor()
	uid=request.session['uid']
	t1=request.GET['t1']
	t2=request.GET['t2']
	t3=request.GET['t3']
	t4=request.GET['t4']
	t5=request.GET['t5']
	t6=request.GET['t6']
	sql="update user set address='%s',city='%s',district='%s',pincode='%s',phno='%s' where rid='%s'"%(t2,t3,t4,t5,t6,uid)
	cursor.execute(sql)
	h="<script>alert('success');window.location='/profileupdate/';</script>"
	return HttpResponse(h)


def deleteuser(request):
	cursor=connection.cursor()
	id=request.GET['id']
	sql="delete from user where rid='%s'"%(id)
	cursor.execute(sql)
	sql="delete from login where uid='%s'"%(id)
	cursor.execute(sql)
	h="<script>alert('success');window.location='/viewusers/';</script>"
	return HttpResponse(h)

def deletecategory(request):
	cursor=connection.cursor()
	id=request.GET['key']
	sql="delete from addcategory where id='%s'"%(id)
	cursor.execute(sql)
	h="<script>alert('success');window.location='/addcategory/';</script>"
	return HttpResponse(h)

def test(request):
    cur=connection.cursor()
    cur2=connection.cursor()
    cur1=connection.cursor()
    list=[]
    list2=[]
    list1=[]
    s="select * from addauction where state=1"
    cur.execute(s)
    result=cur.fetchall()
    for row in result:
        bid=row[0]
        w={'bid':row[0],'itemname':row[1],'category':row[2],'img':row[3],'description':row[4],'startamount':row[5],'date':row[6],'rqid':row[7],'status':row[8],'state':row[9]}
        list.append(w)
        s2="select max(bidamount) as bidamt from bidding where bidid='%s'"%(bid)
        s1="SELECT bidamount from bidding where bidamount=(select max(bidamount) as bidamount from bidding) and bidid='%s'"%(bid)
        cur1.execute(s1)
        cur2.execute(s2)
        result2=cur2.fetchall()
        for row2 in result2:
            bidtop=row2[0]
            w1={'bidamt':row2[0]}
            list1.append(w1)
        result1=cur1.fetchall()
        for row1 in result1:
            bidamt=row1[0]
            w2={'bidamount':row2[0]}
            list2.append(w2)
	return render(request,'test.html',{'list':list,'list2':list2,'list1':list1,})
    
def addexchange(request):
    cur=connection.cursor()
    cur2=connection.cursor()
    cur1=connection.cursor()
    list=[]
    list2=[]
    list1=[]
    s="select * from addauction where state=1"
    cur.execute(s)
    result=cur.fetchall()
    for row in result:
        bid=row[0]
        w={'bid':row[0],'itemname':row[1],'category':row[2],'img':row[3],'description':row[4],'startamount':row[5],'date':row[6],'rqid':row[7],'status':row[8],'state':row[9]}
        list.append(w)
        s2="select max(bidamount) as bidamt from bidding where bidid='%s'"%(bid)
        s1="SELECT bidamount from bidding where bidamount=(select max(bidamount) as bidamount from bidding) and bidid='%s'"%(bid)
        cur1.execute(s1)
        cur2.execute(s2)
        result2=cur2.fetchall()
        for row2 in result2:
            bidtop=row2[0]
            w1={'bidamt':row2[0]}
            list1.append(w1)
        result1=cur1.fetchall()
        for row1 in result1:
            bidamt=row1[0]
            w2={'bidamount':row2[0]}
            list2.append(w2)
	return render(request,'addexchange.html',{'list':list,'list2':list2,'list1':list1,})

def exchg(request):
    id=request.GET['bid']
    cur=connection.cursor()
    list=[]
    list2=myprod(request)
    s="select * from addcategory"
    cur.execute(s)
    result=cur.fetchall()
    for row in result:
        w={'id':row[0],'category':row[1],'bid':id}
        list.append(w)
    return render(request,'exchg.html',{'list':list,'list1':list2,'uid':request.session['uid'],'bid':id})	

def exchgact(request):
    if request.method == "POST":
        MyProfileForm = pform1(request.POST, request.FILES)
        if MyProfileForm.is_valid():
            profile =pmodel1()
            profile.epname = MyProfileForm.cleaned_data["epname"]
            profile.epdesc =request.POST["desc"]
            profile.ecategory =request.POST["category"]
            profile.estatus = "requested"
            profile.eprate = request.POST["amt"]
            profile.bid = request.POST["bid"]
            profile.uid = request.session['uid']
            profile.epimg = MyProfileForm.cleaned_data["epimg"]
            profile.save()
            html = "<script>alert('successfully added! ');window.location='/addexchange/';</script>"
            saved = True
	else:
		MyProfileForm = pform1()
	return HttpResponse(html)

# def exchangereq(request):
#     cur=connection.cursor()
#     list=[]
#     uid = request.session['uid']
#     s="select * from exchproduct inner join bidding on bidding.bidid=exchproduct.bid inner join addauction on addauction.bid=bidding.bidid   WHERE exchproduct.uid='%s' "%(uid)
#     cur.execute(s)
#     result=cur.fetchall()
#     for row in result:
#         s=row[1]
#         d=s.capitalize()
#         w={'epid':row[0],'epname':row[1],'ecategory':row[2],'edesc':row[3],'epimg':row[4],'eprate':row[5],'uid':row[6],'estatus':row[7],'bid':row[8],'no':row[9],'bidid':row[10],'bidpid':row[11],'bidamount':row[12],'email':row[13],'itemname':row[16],'img':row[18],'description':row[19],'date':row[21]}
#         list.append(w)
#     return render(request,'exchangereq.html',{'list':list,'uid':request.session['uid'],'utype':request.session['utype']})

# def exchangereqadm(request):
#     cur=connection.cursor()
#     list=[]
#     s="select * from exchproduct inner join bidding on bidding.bidid=exchproduct.bid inner join addauction on addauction.bid=bidding.bidid"
#     cur.execute(s)
#     result=cur.fetchall()
#     for row in result:
#         s=row[1]
#         d=s.capitalize()
#         w={'epid':row[0],'epname':row[1],'ecategory':row[2],'edesc':row[3],'epimg':row[4],'eprate':row[5],'uid':row[6],'estatus':row[7],'bid':row[8],'no':row[9],'bidid':row[10],'bidpid':row[11],'bidamount':row[12],'email':row[13],'itemname':row[16],'img':row[18],'description':row[19],'date':row[21]}
#         list.append(w)
#     return render(request,'exchangereqadm.html',{'list':list})


def myitems(request):
	cur=connection.cursor()
	cur1=connection.cursor()
	cur2=connection.cursor()
	uid=request.session['uid']
	list=[]
	bidtop=""
	bidpid=""
	bidamt="0"
	strt="0"
	s="select * from addauction where state=1"
	print s
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
		bid=row[0]
		strt=int(row[5])
		s=row[1]
		d=s.capitalize()
		now = date.today()
		dt=row[6].strftime("%YYYY-%mm-%dd")
		d1 = now.strftime("%YYYY-%mm-%dd")
		if(d1>dt):
			stat='expired'
		elif (d1==dt):
			stat='active'
		else:
			stat='waiting'
		s1="select max(bidamount) as bidamt from bidding where bidid='%s'"%(bid)
		print s1
		cur1.execute(s1)
		result1=cur1.fetchall()
		for row1 in result1:
			if row1[0]:
				bidamt=int(row1[0])
			else:
				bidamt=int(0)
			print bidamt
			print strt
			if((bidamt) > (strt)):
				amt2='y'
			else:
				amt2='n'
		
		print stat
		print bidamt
		print strt
		print amt2
		s2="select bidamount,bidpid from bidding where bidamount=(select max(bidamount) from bidding where bidid='%s')AND bidid='%s'"%(bid,bid)
		print s2
		cur2.execute(s2)
		if(cur2.rowcount>0):
			result2=cur2.fetchall()
			for row2 in result2:
				bidtop=int(row2[0])
				bidpid=row2[1]
		else:
			print "h"
			bidtop=int(0)
		print bidtop
		w={'bid':row[0],'itemname':row[1],'category':row[2],'img':row[3],'description':row[4],'startamount':row[5],'date':row[6],'rqid':row[7],'status':row[8],'state':row[9],'bidamt':bidamt,'d':d,'stat':stat,'amt2':amt2,'bidtop':bidtop,'bidpid':bidpid}
		list.append(w)
		print w
	return render(request,'myitems.html',{'list':list,'uid':request.session['uid'],'utype':request.session['utype']})

def viewauctions(request):
	cur=connection.cursor()
	list=[]
	s="select * from addauction where state=0"
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
		s=row[1]
		d=s.capitalize()
		w={'bid':row[0],'itemname':row[1],'category':row[2],'img':row[3],'description':row[4],'startamount':row[5],'date':row[6],'rqid':row[7],'status':row[8],'state':row[9],'d':d}
		list.append(w)
	return render(request,'viewauctions.html',{'list':list,'uid':request.session['uid'],'utype':request.session['utype']})

def sell(request):
	cur=connection.cursor()
	list=[]
	#list2=myprod(request)
	s="select * from addcategory"
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
		w={'id':row[0],'category':row[1]}
		list.append(w)
	return render(request,'sell.html',{'list':list,'uid':request.session['uid'],'utype':request.session['utype'],'today':today})

def payment(request):
	cur=connection.cursor()
	bidno=request.GET['id']
	bamt=request.GET['amt']
	
	return render(request,'pay.html',{'bidno':bidno,'uid':request.session['uid'],'bamt':bamt})

def payact(request):
	cursor=connection.cursor()
	bidno=request.GET['bidno']
	bamt=request.GET['amt']
	sql="insert into payment(amt,bid,uid) values(%s,%s,%s)"%(bamt,bidno,request.session['uid'])
	cursor.execute(sql)
	h="<script>alert('paid');window.location='/biddingdetails/';</script>"
	return HttpResponse(h)

def vauction(request):
	cur=connection.cursor()
	
	list1=[]
	list=[]

	uid=request.session['uid']
	s="select * from addauction where state=1 and rqid='%s'"%(uid)
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
		w={'bid':row[0],'itemname':row[1],'category' : row[2],'img': row[3],'description' : row[4],'startamount': row[5],'date' : row[6],'rqid': row[7],'status': row[8],'state': row[9]}
		list1.append(w)
	
	s1="select * from biditem,user where biditem.bidto=user.rid"
	cur.execute(s1)
	result1=cur.fetchall()
	for row1 in result1:
		w1={'bidrq':row1[0],'bidno':row1[1],'bidto' : row1[2],'amount': row1[3],'name':row1[5],'email' : row1[11],'phno': row1[10]}
		list.append(w1)
	
	return render(request,'vauction.html',{'list1':list1,'list':list,'uid':request.session['uid'],'utype':request.session['utype']})		

def vauctions(request):
	cur=connection.cursor()
	
	list1=[]
	list=[]

	uid=request.GET['id']
	s="select * from addauction where state=1 and rqid='%s'"%(uid)
	print s
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
		w={'bid':row[0],'itemname':row[1],'category' : row[2],'img': row[3],'description' : row[4],'startamount': row[5],'date' : row[6],'rqid': row[7],'status': row[8],'state': row[9]}
		list1.append(w)
	
	s1="select * from biditem,user where biditem.bidto=user.rid"
	cur.execute(s1)
	result1=cur.fetchall()
	for row1 in result1:
		w1={'bidrq':row1[0],'bidno':row1[1],'bidto' : row1[2],'amount': row1[3],'name':row1[5],'email' : row1[11],'phno': row1[10]}
		list.append(w1)
	
	return render(request,'vauctions.html',{'list1':list1,'list':list,'uid':request.session['uid'],'utype':request.session['utype']})

def biddingdetails(request):
	cur=connection.cursor()
	cur2=connection.cursor()
	cur3=connection.cursor()
	list=[]
	m=""
	nm=""
	bto=""
	bamt=0
	status1=""
	uid=request.session['uid']
	s="SELECT * FROM  addauction inner join bidding on addauction.bid=bidding.bidid inner join user on bidding.email= user.email WHERE status='for sale' and state=1 and uid='%s' and bidamount in (select max(bidamount) from bidding where uid=%s group by bidid)"%(uid,uid)
	print s
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
		bid=row[0]
		
		s2="select max(bidamount) as m from bidding where uid=%s and bidid='%s'"%(uid,bid)
		print s2
		cur2.execute(s2)
		result2=cur2.fetchall()
		for rw in result2:
			m=rw[0]
		cur1=connection.cursor()
		list1=[]
		s1="select * from biditem where bidno='%s'"%(bid)
		print s1
		cur1.execute(s1)
		if(cur1.rowcount>0):
			# cur2.execute("update biditem set bidto=%s,amount=%s where")
			result1=cur1.fetchall()
			for row1 in result1:
				w1={'bidrq':row1[0],'bidno':row1[1],'bidto' : row1[2],'amount': row1[3]}
				list1.append(w1)
		# else:
			
			# s2="select * from bidding where bidamount=(select max(bidamount) from bidding where bidid='%s')"%(bid)
			# print s2
			# cur2.execute(s2)
			# result2=cur2.fetchall()
			# for rw in result2:
			# 	cur2.execute("insert into biditem(bidno,bidto,amount) values('%s','%s','%s')"%(bid,rw[5],rw[3]))
		
		s3="select name,rid,amount from biditem inner join user on biditem.bidto=user.rid where bidno='%s'"%(bid)
		print s3
		cur3.execute(s3)
		result3=cur3.fetchall()
		# for row2 in result2:
			
		for row3 in result3:
			nm=row3[0]
			bto=row3[1]
			bamt=row3[2]
			status1=pay(bid)
			print nm
			print bto
			if(status1=='paid'):
				status1='paid'
			else:
				status1='pay'
		w={'bid':row[0],'itemname':row[1],'category' : row[2],'img': row[3],'description' : row[4],'startamount': row[5],'date' : row[6].strftime("%Y-%m-%d"),'rqid': row[7],'status': row[8],'state': row[9],'no':row[10],'bidid':row[11],'bidpid':row[12],'bidamount':row[13],'email':row[14],'uid':row[15],'rid':row[16],'name':row[17],'m':m,'nm':nm,'bto':bto,'bamt':bamt,'status1':status1}
		list.append(w)
	return render(request,'biddingdetails.html',{'list':list,'uid':request.session['uid'],'utype':request.session['utype'],'today':today})	

def pay(bid):
	s="select * from payment where bid='%s'"%(bid)
	cur=connection.cursor()
	cur.execute(s)
	result=cur.fetchall()
	if(cur.rowcount>0):
		status='paid'
	else:
		status='not paid'
	return status


def myprod(request):
	cur=connection.cursor()
	cur1=connection.cursor()
	cur2=connection.cursor()
	list1=[]
	list3=[]
	list4=[]
	uid=request.session['uid']
	s="select * from addauction where state=1 and rqid='%s'"%(uid)
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
		bid=row[0]
		init=row[5]

		q = "select max(bidamount) as bidamt,email from bidding where bidid='%s'"%(bid)
		cur1.execute(q)
		if(cur1.rowcount>0):
			result1=cur1.fetchall()
			for row1 in result1:
				bidamt=row[0]
				if (init>bidamt):
					bamt=row1[0]
				else:
					bamt=init
				w1={'bidamt':row1[0],'email':row1[1],'bamt':bamt}
				em=row1[1]
				list3.append(w1)
			sql="select name,phno from user where email='%s'"%(em)
			cur2.execute(sql)
			result2=cur2.fetchall()
			for row2 in result2:
				w2={'name':row2[0],'phno':row2[1]}
				name=row2[0]
				phno=row2[1]
				list4.append(w2)
		w={'bid':row[0],'itemname':row[1],'category' : row[2],'img': row[3],'description' : row[4],'startamount': row[5],'date' : row[6],'rqid': row[7],'status': row[8],'state': row[9],'bamt':bamt,'email':em,'name':name,'phno':phno}
		list1.append(w)
	return list1
	#return render(request,'sell.html',{'list1':list1,'uid':request.session['uid'],'utype':request.session['utype']})

def adminfeedback(request):
	cur=connection.cursor()
	list=[]
	s="select * from feedback"
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
	    w={'fid':row[0],'description':row[1]}
	    list.append(w)
	return render(request,'adminfeedback.html',{'list':list,'uid':request.session['uid'],'utype':request.session['utype']})

def auctiondetails(request):
	cur=connection.cursor()
	cur1=connection.cursor()
	list=[]
	s="SELECT * FROM  addauction inner join bidding on addauction.bid=bidding.bidid inner join user user on bidding.email= user.email   WHERE status='for sale' and state=1"
	cur.execute(s)
	result=cur.fetchall()
	for row in result:
		bid=row[0]
		s3="select name from biditem inner join user on biditem.bidto=user.rid where bidno='%s'"%(bid)
		cur1.execute(s3)
		result1=cur1.fetchall()
		for row1 in result1:
			nameto=row1[0]
		w={'bid':row[0],'itemname':row[1],'category' : row[2],'img': row[3],'description' : row[4],'startamount': row[5],'date' : row[6],'rqid': row[7],'status': row[8],'state': row[9],'no': row[10],'bidid': row[11],'bidpid': row[12],'bidamount': row[13],'email': row[14],'uid': row[15],'name': row[17],'nameto':nameto}
		list.append(w)
	return render(request,'auctiondetails.html',{'list':list})


def addaction(request):
    if request.method == "POST":
        MyProfileForm = pform(request.POST, request.FILES)
        if MyProfileForm.is_valid():
            profile =pmodel()
            profile.itemname = MyProfileForm.cleaned_data["itemname"]
            profile.status = "for sale"
            profile.state = "1"
            profile.state = request.session['uid']
            profile.description = request.POST["desc"]
            profile.date = request.POST["date"]
            profile.startamount = request.POST["amt"]
            profile.category = request.POST["category"]
            profile.img = MyProfileForm.cleaned_data["img"]
            profile.save()
            html = "<script>alert('successfully added! ');window.location='/adminhome/';</script>"
            saved = True
	else:
		MyProfileForm = pform()
	return HttpResponse(html)

def sellaction(request):
    if request.method == "POST":
        MyProfileForm = pform(request.POST, request.FILES)
        if MyProfileForm.is_valid():
            profile =pmodel()
            profile.itemname = MyProfileForm.cleaned_data["itemname"]
            profile.status = "for sale"
            profile.state = "1"
            profile.rqid = request.session['uid']
            profile.description = request.POST["desc"]
            profile.date = request.POST["date"]
            profile.startamount = request.POST["amt"]
            profile.category = request.POST["category"]
            profile.img = MyProfileForm.cleaned_data["img"]
            profile.save()
            html = "<script>alert('successfully added! ');window.location='/sell/';</script>"
            saved = True
	else:
		MyProfileForm = pform()
	return HttpResponse(html)
    
def delveh(request):
	cur=connection.cursor()
	id=request.GET['id']
	s="delete from addauction where bid=%s"%id
	cur.execute(s)
	html = "<script>alert('successfully Deleted! ');window.location='/vauction/';</script>"
	return HttpResponse(html)

#html = "<script>alert('Failed');window.location='/addacuctionitem/';</script>"
def men(request):
	return render(request,'men.html')
	
def pdt_dtl(request):
	return render(request,'product_detail.html')	

def cart(request):
	return render(request,'cart.html')

def checkout(request):
	return render(request,'checkout.html')

def order_complete(request):
	return render(request,'order-complete.html')

def addtowishlist(request):
	return render(request,'add-to-wishlist.html')

	