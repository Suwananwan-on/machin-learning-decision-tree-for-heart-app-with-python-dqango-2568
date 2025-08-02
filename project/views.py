from django.shortcuts import render, HttpResponseRedirect
from joblib import load

model = load(r'C:\Users\LAB9210\Desktop\suwanan_nextjs\hart-app\python-django-decision-tree2568 - Copy\python-django-decision-tree2568\heart_model.pkl')

def predictor(request):
    if request.method == 'POST':
        age = request.POST['age']
        currentSmoker = request.POST['currentSmoker']
        cigsPerDay = request.POST['cigsPerDay']
        BPMeds = request.POST['BPMeds']
        prevalentHyp = request.POST['prevalentHyp']
        diabetes = request.POST['diabetes']
        totCho = request.POST['totCho']
        lsysBP = request.POST['lsysBP']
        diaBP = request.POST['diaBP']
        BMI = request.POST['BMI']
        heartRate = request.POST['heartRate']
        glucose = request.POST['glucose']
        Gender_ = request.POST['Gender_']
        education_ = request.POST['education_']
        prevalentStroke_ = request.POST['prevalentStroke_']
        
        y_pred = model.predict([[age,currentSmoker,cigsPerDay,BPMeds,prevalentHyp,diabetes,totCho,lsysBP,diaBP,BMI,heartRate,glucose,Gender_,education_,prevalentStroke_]]) 
        return render(request, 'result.html', {'result':y_pred})
    return render(request, 'form.html')

# def index(request):
#     return render(request,'index.html')