from django.shortcuts import render
from django.contrib.auth.hashers import check_password
# Create your views here.

def main(request):
    return render(request,"index.html")

def login(request):
    return render(request,"login.html")

def signuppage(request):
    return render(request,"signuppage.html")

def customer(request):
    return render(request,"customerlist.html")




from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from .models import Employee

def signup(request):
    if request.method == 'POST':
        employee_no = request.POST['employee_no']
        employee_name = request.POST['employee_name']
        password = make_password(request.POST['password'])

        # 社員番号の重複チェック
        if Employee.objects.filter(employee_no=employee_no).exists():
            messages.error(request, 'この社員番号はすでに登録されています。')
            return redirect('signup')

        # 新規登録
        Employee.objects.create(
            employee_no=employee_no,
            employee_name=employee_name,
            password=password
        )

        messages.success(request, '登録が完了しました。ログインしてください。')
        return redirect('login')

    return render(request, 'signup.html')




def login(request):
    if request.method == 'POST':
        employee_no = request.POST['employee_no']
        password = request.POST['password']

        try:
            employee = Employee.objects.get(employee_no=employee_no)
        except Employee.DoesNotExist:
            messages.error(request, '従業員番号またはパスワードが違います。')
            return redirect('login')

        if check_password(password, employee.password):
            # セッションに保存
            request.session['employee_no'] = employee.employee_no
            request.session['employee_name'] = employee.employee_name

            return redirect('customerlist')  # ログイン後のトップ
        else:
            messages.error(request, '従業員番号またはパスワードが違います。')
            return redirect('login')

    return render(request, 'login.html')

from .models import Customer
def customerlist(request):
    customers = Customer.objects.all()
    return render(request, "customerlist.html", {"customers": customers})