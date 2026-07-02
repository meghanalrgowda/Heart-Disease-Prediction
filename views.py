from django.shortcuts import render
from django.contrib.auth.models import User,auth
from django.http import HttpResponseRedirect
from django.contrib import messages
# Create your views here.
def index(request):
    return render(request,"index.html")

def home(request):
    return render(request,"nav.html")

def contact(request):
    return render(request,"contact.html")

def Register(request):
    if request.method=="POST":
        f=request.POST['fname']
        l=request.POST['lname']
        u=request.POST['uname']
        e=request.POST['email']
        p1=request.POST['psw']
        p2=request.POST['psw1']
        if p1==p2:
            if User.objects.filter(username=u).exists():
                messages.info(request,"Username Exists")
                return render(request,"Register.html")
            elif User.objects.filter(email=e).exists():
                messages.info(request,"Email Exists")
                return render(request,"Register.html")
            else:
        
                user=User.objects.create_user(first_name=f,last_name=l,
        email=e,username=u,password=p1)
                return HttpResponseRedirect('Login')
        else:
            messages.info(request,"Password Not Matching")
            return render(request,"Register.html")
    else:
        return render(request,"Register.html")
    return render(request,"Register.html")

def Login(request):
    if request.method=="POST":
        uname=request.POST['uname']
        psw=request.POST['psw']
        user=auth.authenticate(username=uname,password=psw)
        if user is not None:
            auth.login(request,user)
            return HttpResponseRedirect('/')
        else:
            messages.info(request,"Invalid Credentials")
            return render(request,"Login.html")
    return render(request,"Login.html")

def Logout(request):
    auth.logout(request)
    return HttpResponseRedirect('/')

def heart(request):
    return render(request,"heart.html")

def heartpredict(request):
    if request.method=="POST":
        Age=int(request.POST['Age'])
        Sex=request.POST['Sex']
        Chest_pain=int(request.POST['Chest_pain'])
        Blood_pressure=int(request.POST['Blood_pressure'])
        Cholestrol=int(request.POST['Cholestrol'])
        Diabetes=request.POST['Diabetes']
        Rest_ecg=int(request.POST['Rest_ecg'])
        Heart_rate=int(request.POST['Heart_rate'])
        
        import pandas as pd
        df=pd.read_csv("static/dataset/heart.csv")
        print(df.head())
        print("Null Values")
        print(df.isnull().sum())

        from sklearn.preprocessing import LabelEncoder
        l=LabelEncoder()
        l.fit_transform([Sex,Diabetes])
        Sex1=l.fit_transform([Sex])
        Diabetes1=l.fit_transform([Diabetes])

        Sex_new1=l.fit_transform(df["Sex"])
        Diabetes_new1=l.fit_transform(df["Diabetes"])
        
        df["Sex"]=Sex_new1
        df["Diabetes"]=Diabetes_new1
        X=df.drop("target",axis=1)
        y=df["target"]
        from sklearn.linear_model import LogisticRegression
        log=LogisticRegression()
        log.fit(X,y)
        import numpy as np 
        pred_input=np.array([[Age,Sex1,Chest_pain,Blood_pressure,Cholestrol,Diabetes1,Rest_ecg,Heart_rate]],dtype=object)
        predicted_output=log.predict(pred_input)
        return render(request,"heartpredict.html",{"Age":Age,"Sex":Sex,"Chest_pain":Chest_pain,"Blood_pressure":Blood_pressure,"Cholestrol":Cholestrol,"Diabetes":Diabetes,"Rest_ecg":Rest_ecg,"Heart_rate":Heart_rate,"prediction":predicted_output})
    return render(request,"heartpredict.html")