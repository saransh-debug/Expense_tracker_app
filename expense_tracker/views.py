from django.shortcuts import render , redirect
from .models import *
from django.contrib import messages
from django.db.models import Sum
# Create your views here.

def home(request):
   

    if request.method == 'POST':
        data = request.POST
        task_name = data.get('task_name')
        expense = data.get('expense')

        if  task_name  is None:
            messages.info(request, "fields can't be null")
            
            return redirect('home')
        
        try :
            expense = float(expense)
        except:
             messages.info(request, "expense should be a number")
            
             return redirect('home')
        
        tracker.objects.create(
                task_name = task_name ,
                expense = expense)
        return redirect('home')
        
    frontend_data= tracker.objects.all()
    
    
    total_balance = tracker.objects.aggregate( total_sum =  Sum('expense'))
    
   
    income = tracker.objects.filter(expense__gte = 0).aggregate(total_income = Sum('expense'))
    expense  = tracker.objects.filter(expense__lt = 0).aggregate(total_expense = Sum('expense'))
    print(income['total_income'])
    print(expense['total_expense'])
    
    context = {'data':frontend_data ,
               'total_balance':total_balance['total_sum'],
               'income':income['total_income'],
               'expense':expense['total_expense']}
    return render(request , 'index.html'  , context )


def delete_task(request , uuid):
    tracker.objects.get(uuid = uuid).delete()
    return redirect('home')