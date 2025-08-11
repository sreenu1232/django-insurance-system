from random import randint

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import JsonResponse, HttpResponseRedirect
from django.shortcuts import render, redirect
from .forms import *
from .models import *

# Create your views here.

def index(request):
    return render(request, "index.html")

def dashboard(request):
    user = Registration.objects.all()
    policy = Policy.objects.all()
    category = Category.objects.all()
    subcategory = Subcategory.objects.all()
    holder = Apply.objects.all()
    disapproved = Apply.objects.filter(status="3")
    approved = Apply.objects.filter(status="2")
    pending = Apply.objects.filter(status="1")
    return render(request, "admin_dashboard.html", locals())

def user_dashboard(request):
    return render(request, "user_dashboard.html")

def admin_login(request):
    if request.method == "POST":
        uname = request.POST['username']
        pwd = request.POST['password']
        user = authenticate(username=uname, password=pwd)
        if user:
            if user.is_staff:
                login(request, user)
                messages.success(request, "Login Successful")
                return redirect('dashboard')
            else:
                messages.success(request, "Invalid User")
                return redirect('admin_login')
    return render(request, "admin_login.html")

@login_required(login_url='/admin_login/')
def logout_admin(request):
    logout(request)
    messages.success(request, "logout Successful")
    return redirect('admin_login')

@login_required(login_url='/rto_login/')
def admin_change_password(request):
    user = User.objects.get(username=request.user.username)
    if request.method == "POST":
        n = request.POST['pwd1']
        c = request.POST['pwd2']
        o = request.POST['pwd3']
        if c == n:
            u = User.objects.get(username__exact=request.user.username)
            u.set_password(c)
            u.save()
            messages.success(request, "Password changed successfully")
            return redirect('/')
        else:
            messages.success(request, "New password and confirm password are not same.")
            return redirect('admin_change_password')
    return render(request, 'admin_change_password.html')

def reg_user(request):
    data = Registration.objects.all()
    d = {'data': data}
    return render(request, "reg_user.html", d)

@login_required(login_url='/admin_login/')
def delete_user(request, pid):
    data = User.objects.get(id=pid)
    data.delete()
    messages.success(request, "Delete Successful")
    return redirect('reg_user')

@login_required(login_url='/admin_login/')
def add_subadmin(request, pid=None):
    user = None
    register = None
    if pid:
        user = User.objects.get(id=pid)
        register = Registration.objects.get(user=user)
    if request.method == "POST":
        form = RegistrationForm(request.POST, request.FILES, instance=register)
        if form.is_valid():
            new_register = form.save()
            if pid:
                new_user = User.objects.filter(id=pid).update(username=request.POST['email'])
            else:
                try:
                    new_user = User.objects.create_user(username=request.POST['email'], password=request.POST['password'])
                    new_register.user = new_user
                    new_register.save()
                    messages.success(request, "Registration Successful")
                    return redirect('view_register')
                except:
                    messages.success(request, "User already exists")
                    return redirect('add_subadmin')
    return render(request, 'add_subadmin.html', locals())


@login_required(login_url='/admin_login/')
def add_category(request, pid=None):
    category = None
    if pid:
        category = Category.objects.get(id=pid)
    if request.method == "POST":
        category = CategoryForm(request.POST, request.FILES, instance=category)
        if category.is_valid():
            new_category = category.save()
            new_category.save()
        if pid:
            messages.success(request, "Update Category Successful")
            return redirect('view_category')
        else:
            messages.success(request, "Add Category Successful")
            return redirect('view_category')
    return render(request, 'add_category.html', locals())

@login_required(login_url='/admin_login/')
def view_category(request):
    data = Category.objects.all()
    d = {'data': data}
    return render(request, "view_category.html", d)

@login_required(login_url='/admin_login/')
def delete_category(request, pid):
    data = Category.objects.get(id=pid)
    data.delete()
    messages.success(request, "Delete Successful")
    return redirect('view_category')

@login_required(login_url='/admin_login/')
def add_subcategory(request, pid=None):
    subcategory = None
    if pid:
        subcategory = Subcategory.objects.get(id=pid)
    if request.method == "POST":
        subcategory = SubcategoryForm(request.POST, request.FILES, instance=subcategory)
        if subcategory.is_valid():
            new_subcategory = subcategory.save()
            new_subcategory.save()
        if pid:
            messages.success(request, "Update Successful")
            return redirect('view_subcategory')
        else:
            messages.success(request, "Add Successful")
            return redirect('view_subcategory')
    mycategory = Category.objects.all()
    return render(request, 'add_subcategory.html', locals())

@login_required(login_url='/admin_login/')
def view_subcategory(request):
    data = Subcategory.objects.all()
    d = {'data': data}
    return render(request, "view_subcategory.html", d)

@login_required(login_url='/admin_login/')
def delete_subcategory(request, pid):
    data = Subcategory.objects.get(id=pid)
    data.delete()
    messages.success(request, "Delete Successful")
    return redirect('view_subcategory')

@login_required(login_url='/admin_login/')
def add_policy(request, pid=None):
    categoryid = request.GET.get('category', None)
    subcategory = None
    category = None
    policy = None
    if pid:
        policy = Policy.objects.get(id=pid)
        subcategory = Subcategory.objects.filter(category=policy.category)
    # if categoryid:
    #     getcategory = Category.objects.get(id=categoryid)
    #     subcategory = Subcategory.objects.filter(category=getcategory)
    if request.method == "POST":
        policy = PolicyForm(request.POST, request.FILES, instance=policy)
        if policy.is_valid():
            new_policy = policy.save()
            new_policy.save()
        messages.success(request, "Save Policy Successful")
        return redirect('view_policy')
    mycategory = Category.objects.all()
    return render(request, 'add_policy.html', locals())

def subcategory(request):
    categoryid = request.GET.get('category', None)
    subcategory = Subcategory.objects.filter(category__id=categoryid)
    return render(request, 'subcategory.html', locals())

@login_required(login_url='/admin_login/')
def view_policy(request):
    data = Policy.objects.all()
    d = {'data': data}
    return render(request, "view_policy.html", d)

@login_required(login_url='/admin_login/')
def delete_policy(request, pid):
    data = Policy.objects.get(id=pid)
    data.delete()
    messages.success(request, "Delete Successful")
    return redirect('view_policy')

def user_registration(request, pid=None):
    user = None
    register = None
    if pid:
        user = User.objects.get(id=pid)
        register = Registration.objects.get(user=user)
    if request.method == "POST":
        form = RegistrationForm(request.POST, request.FILES, instance=register)
        if form.is_valid():
            new_user = User.objects.create_user(username=request.POST['username'], first_name=request.POST['firstname'], password=request.POST['password'])
            new_register = form.save()
            new_register.user = new_user
            new_register.save()
            messages.success(request, "Registration Successful")
            return redirect('user_login')
    return render(request, 'user_register.html', locals())

def user_login(request):
    if request.method == "POST":
        email = request.POST['email']
        pwd = request.POST['password']
        user = authenticate(username=email, password=pwd)
        if user:
            if user.is_staff:
                messages.success(request, "Invalid User")
                return redirect('user_login')
            else:
                login(request, user)
                messages.success(request, "User Login Successful")
                return redirect('user_dashboard')
        else:
            messages.success(request, "Invalid User")
            return redirect('user_login')
    return render(request, "user_login.html")

@login_required(login_url='/user_login/')
def logout_user(request):
    logout(request)
    messages.success(request, "logout Successful")
    return redirect('user_login')

@login_required(login_url='/rto_login/')
def user_change_password(request):
    user = User.objects.get(username=request.user.username)
    if request.method == "POST":
        n = request.POST['pwd1']
        c = request.POST['pwd2']
        o = request.POST['pwd3']
        if c == n:
            u = User.objects.get(username__exact=request.user.username)
            u.set_password(c)
            u.save()
            messages.success(request, "Password changed successfully")
            return redirect('/')
        else:
            messages.success(request, "New password and confirm password are not same.")
            return redirect('user_change_password')
    return render(request, 'user_change_password.html')

@login_required(login_url='/user_login/')
def user_profile(request):
    if request.method == "POST":
        fname = request.POST['firstname']
        uname = request.POST['username']
        mobile = request.POST['mobile']
        gender = request.POST['gender']

        user = User.objects.filter(id=request.user.id).update(first_name=fname, username=uname)
        Registration.objects.filter(user=request.user).update(gender=gender, mobile=mobile)
        messages.success(request, "Updation Successful")
        return redirect('user_profile')
    data = Registration.objects.get(user=request.user)
    return render(request, "user_profile.html", locals())

def random_with_N_digits(n):
    range_start = 10**(n-1)
    range_end = (10**n)-1
    return randint(range_start, range_end)

@login_required(login_url='/user_login/')
def apply(request):
    apply = None
    applied = Apply.objects.filter(register__user=request.user)
    applied_list = [i.policy.id for i in applied]
    data = Policy.objects.filter().exclude(id__in=applied_list)
    if request.method == "POST":
        apply = Policy.objects.filter()
        apply = ApplyForm(request.POST, request.FILES, instance=apply)
        if apply.is_valid():
            apply = apply.save()
            apply.policynumber = random_with_N_digits(10)
            data.apply = apply
            data.save()
        Apply.objects.create(policy=apply)
        messages.success(request, "Action Updated")
        return redirect('apply')
    return render(request, "apply.html", locals())

def apply_insurance(request, pid):
    data = Policy.objects.get(id=pid)
    register = Registration.objects.get(user=request.user)
    apply = Apply.objects.create(policy=data, register=register, policynumber=random_with_N_digits(10))
    messages.success(request, 'Insurance policy Applied')
    return redirect('apply')

@login_required(login_url='/admin_login/')
def user_insurance_apply(request):
    data = Apply.objects.filter()
    status = STATUS
    if request.user.is_staff:
        data = data.filter(status=int(request.GET.get('action', 0)))
        return render(request, "admin_insurance_apply.html", locals())
    else:
        data = data.filter(register__user=request.user)
        return render(request, "user_insurance_apply.html", locals())

def change_policy_status(request, pid):
    data = Apply.objects.get(id=pid)
    data.status = request.GET.get('action')
    data.save()
    messages.success(request, "Policy Status Changed")
    return redirect('/user_insurance_apply/?action=1')

@login_required(login_url='/user_login/')
def all_policy(request):
    data = Apply.objects.all()
    d = {'data': data}
    return render(request, "all_policy.html", d)

@login_required(login_url='/user_login/')
def user_add_ticket(request, pid=None):
    ticke = None
    if pid:
        ticke = Ticket.objects.get(id=pid)
    if request.method == "POST":
        ticke = TicketForm(request.POST, request.FILES, instance=ticke)
        if ticke.is_valid():
            reg = Registration.objects.get(user=request.user)
            new_ticke = ticke.save()
            new_ticke.register = reg
            new_ticke.save()
        messages.success(request, "Save Ticke Successful")
        return redirect('user_view_ticket')
    return render(request, 'user_add_ticket.html', locals())

@login_required(login_url='/user_login/')
def user_view_ticket(request):
    reg = Registration.objects.get(user=request.user)
    data = Ticket.objects.filter(register=reg)
    d = {'data': data}
    return render(request, "user_view_ticket.html", d)

@login_required(login_url='/user_login/')
def delete_ticke(request, pid):
    data = Ticket.objects.get(id=pid)
    data.delete()
    messages.success(request, "Delete Successful")
    return redirect('user_view_ticket')

@login_required(login_url='/admin_login/')
def ticketlist(request):
    action = request.GET.get('action')
    if action == "New":
        data = Ticket.objects.filter(status='New')
    elif action == "UnResolved":
        data = Ticket.objects.filter(status='UnResolved')
    elif action == "Resolved":
        data = Ticket.objects.filter(status='Resolved')
    elif action == "Total":
        data = Ticket.objects.filter()
    return render(request, "ticketlist.html", locals())

@login_required(login_url='/admin_login/')
def ticket_detail(request, pid):
    data = Ticket.objects.get(id=pid)
    if request.method == "POST":
        status = request.POST['status']
        data.status = "Resolved"
        data.save()
        Trackinghistory.objects.create(ticket=data, remark=status)
        messages.success(request, "Action Updated")
        return redirect('ticket_detail', pid)
    traking = Trackinghistory.objects.filter(ticket=data).first()
    if request.user.is_staff:
        return render(request, "admin_ticket_detail.html", locals())
    else:
        return render(request, "user_ticket_detail.html", locals())

