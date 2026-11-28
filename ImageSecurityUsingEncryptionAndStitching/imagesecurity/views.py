import json
import math
import os
import random
import smtplib
from django.db.models import Q
from datetime import datetime
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User, Group
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.hashers import check_password, make_password
from django.utils import timezone
from .utils import partition_image, stitch_image, generate_key_sequence, encrypt_image_part, decrypt_image_part

from django.conf import settings

from . models import *
#Admin
# Create your views here.
def login_post(request):
    if 'submit' in request.POST:
        u=request.POST['uname']
        p=request.POST['pwd']
        l=authenticate(username=u, password=p)
        login(request, l)
        if l.groups.filter(name='Admin').exists():
            return HttpResponse('<script>alert("Logged in as admin"); window.location="/adminhome"</script>')
        elif l.groups.filter(name='Client').exists():
            request.session['clid']=l.id #login id
            c=Registration.objects.get(user_id=l.id)
            request.session['cid']=c.id #user id
            return HttpResponse('<script>alert("Logged in as client"); window.location="/clienthome"</script>')
    return render(request,'login.html')

def home(request):
    return render(request,'Bell/index.html')

def adminhome(request):
    return render(request,'Admin/home.html')

def clienthome(request):
    return render(request,'Client/home.html')

def auser(request):
    u=Registration.objects.all()
    return render(request,'Admin/user.html',{'u':u})

def acomplaint(request):
    u=Complaint.objects.all()
    if 'submit' in request.POST:
        r = request.POST['reply']
        id = request.POST['id']
        q=Complaint.objects.get(id=id)
        q.reply=r
        q.save()
        return HttpResponse('<script>alert("Reply send successfully"); window.location="/acomplaint"</script>')

    return render(request,'Admin/complaint.html',{'u':u})

def afeedback(request):
    u=Feedback.objects.all()
    return render(request,'Admin/feedback.html',{'u':u})


