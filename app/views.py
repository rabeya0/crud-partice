from django.shortcuts import render, redirect
from app.models import *

def student(r):
    std=studentmodel.objects.all()
    
    context={
        
        'data':std
        
    }
    return render(r,'student.html',context )

def add(r):
    if r.method=='POST':
        name=r.POST.get('name')
        roll=r.POST.get('roll')
        dep=r.POST.get('dep')
        dob=r.POST.get('dob')
        detais=r.POST.get('detais')
        print(roll)
        studentmodel(
            name=name,
            roll=roll,
            dep=dep,
            dob=dob,
            detais=detais
        ).save()
        
        return redirect('student')
    
    return render(r,'add.html')

def deletestudent(r,id):
    std=studentmodel.objects.get(id=id).delete()
    
    
    return redirect('student.html')

def editstudent(r,id):
    edt=studentmodel.objects.get(id=id)
    context={
        'edit':edt
          
    }
    if r.method =='POST':
        edt.name=r.POST.get('name')
        edt.roll=r.POST.get('roll')
        edt.dep=r.POST.get('dep')
        edt.dob=r.POST.get('dob')
        edt.detais=r.POST.get('detais')
        edt.save()
    
        
        return redirect('student')
  
    return render(r,'editstudent.html',context)
    
 