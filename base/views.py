from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Order ,City ,Student , Deparment ,GENTER_CHOICES
from .forms import OrderForm ,StudentForm,DeparmentForm
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import permission_required
from django.db.models import Count


@login_required
def dashboard(request):
    orders = Order.objects.all().order_by('-id')

    context = {
        'orders': orders,
    }

    return render(request, 'pages/dashboard.html', context)

@login_required
def analytics(request):
    orders = Order.objects.all().order_by('-id')
    query = request.GET.get('search', '')
    
       
    
    if query:
            orders = orders.filter(
                Q(customer__icontains=query) |
                Q(order_id__icontains=query) |
                Q(status__icontains=query)
        )
    total_revenue = sum(
            order.amount or 0
            for order in orders
            if order.status == 'Paid'
    )
    
    context = {
            'orders': orders,
            'total_revenue': total_revenue,
            'query': query,
    }
    return render (request,'pages/analytics.html',context)


@login_required
@permission_required('base.view_order', raise_exception=True)
def orders(request):
    orders = Order.objects.all().order_by('-id')
    query = request.GET.get('search', '')
    cities = City.objects.all()

   

    if query:
        orders = orders.filter(
            Q(customer__icontains=query) |
            Q(order_id__icontains=query) |
            Q(status__icontains=query)
        )
    total_revenue = sum(
        order.amount or 0
        for order in orders
        if order.status == 'Paid'
    )

    context = {
        'orders': orders,
        'total_revenue': total_revenue,
        'query': query,
        'cities':cities
    }

    return render(request, 'pages/orders.html', context,)

@login_required
def customers(request):
    orders = Order.objects.all().order_by('-id')
    query = request.GET.get('search', '')
    
       
    
    if query:
            orders = orders.filter(
                Q(customer__icontains=query) |
                Q(order_id__icontains=query) |
                Q(status__icontains=query)
    )
    total_revenue = sum(
            order.amount or 0
            for order in orders
            if order.status == 'Paid'
    )
    
    context = {
            'orders': orders,
            'total_revenue': total_revenue,
            'query': query,
    }
    return render (request,'pages/customers.html',context)



@login_required
# @permission_required('base.view_student', raise_exception=True)
def student(request):
    cities = City.objects.all()
    query = request.GET.get('search', '')
    departments = Deparment.objects.all()
    department_id = request.GET.get('department_id')
    gender_id = request.GET.get('gender_id')
    
    if department_id:
        students = Student.objects.filter(deparment_id=department_id)

    else:
         students = Student.objects.all().order_by('-id')

    if gender_id:
        students = students.filter(gender=gender_id)

        

    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(subject__icontains=query) |
            Q(city__name__icontains=query)
        )

    return render(request, 'pages/student.html', {
        'students': students,
        'query': query,
        'cities':cities,
        'department_id':department_id,
        'departments':departments,
        
        'gender_id':gender_id
    })


@login_required
def products(request):
    orders = Order.objects.all().order_by('-id')
    query = request.GET.get('search', '')
    
       
    
    if query:
            orders = orders.filter(
                Q(customer__icontains=query) |
                Q(order_id__icontains=query) |
                Q(status__icontains=query)
            )
    total_revenue = sum(
            order.amount or 0
            for order in orders
            if order.status == 'Paid'
    )
    
    context = {
            'orders': orders,
            'total_revenue': total_revenue,
            'query': query,
    }
    return render (request,'pages/products.html',context)


@login_required
def category(request):
    return render (request,'pages/category.html')


@login_required
def reports(request):
    return render (request,'pages/reports.html')




# VIEW ORDER DETAIL
@login_required
def view(request, id):

    order = get_object_or_404(Order, id=id)

    context = {
        'order': order,
    }

    return render(request, 'order/view.html', context)

@login_required
@permission_required('base.add_order', raise_exception=True)
def create(request):

    if request.method == 'POST':

        form = OrderForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('orders')

    else:
        form = OrderForm()

    return render(request, 'order/create.html', {
        'form': form,
        'title': 'Create Order'
    })


@login_required
@permission_required('base.change_order', raise_exception=True)
def update(request, id):

    order = get_object_or_404(Order, id=id)

    if request.method == 'POST':

        form = OrderForm(request.POST, instance=order)

        if form.is_valid():
            form.save()
            return redirect('orders')

    else:
        form = OrderForm(instance=order)

    return render(request, 'order/update.html', {
        'form': form,
        'title': 'Update Order'
    })

@login_required
@permission_required('base.delete_order', raise_exception=True)
def delete(request, id):
    

    order = get_object_or_404(Order, id=id)

    if request.method == 'POST':
        order.delete()
        return redirect('orders')

    return render(request, 'order/delete.html', {
        'order': order
    })


# student 
 
@login_required
@permission_required('base.add_student', raise_exception=True)
def stu_create(request):

    if request.method == 'POST':

        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(request, 'Student created successfully!')

            return redirect('student')

    else:
        form = StudentForm()

    return render(request, 'students/stu_create.html', {
        'form': form
    })


# Student Update
@login_required
@permission_required('base.change_student', raise_exception=True)
def stu_update(request, id):

    student_obj = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        form = StudentForm(request.POST, instance=student_obj)

        if form.is_valid():
            form.save()

            messages.success(request, 'Student updated successfully!')

            return redirect('student')

    else:
        form = StudentForm(instance=student_obj)

    return render(request, 'students/stu_update.html', {
        'form': form,
        'student': student_obj
    })


# Student View
@login_required
@permission_required('base.view_student', raise_exception=True)
def stu_view(request, id):

    student_obj = get_object_or_404(Student, id=id)

    return render(request, 'students/stu_view.html', {
        'student': student_obj
    })


# Student Delete
@login_required
@permission_required('base.delete_student', raise_exception=True)
def stu_delete(request, id):

    student_obj = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        student_obj.delete()

        messages.success(request, 'Student deleted successfully!')

        return redirect('student')

    return render(request, 'students/stu_delete.html', {
        'student': student_obj
    })


from django.db.models import Count

def deperment(request):
    cities = City.objects.all()

    students = Student.objects.all()

    deparments = Deparment.objects.annotate(
        student_count=Count('students')
    )

    context = {
        'students': students,
        'deparments': deparments,
        'cities':cities
    }

    return render(request, 'pages/deperment.html', context)


def de_create(request):

    if request.method == 'POST':
        form = DeparmentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Department created successfully!')
            return redirect('deperment')

    else:
        form = DeparmentForm()

    context = {
        'form': form
    }

    return render(request, 'deperment/de_create.html', context)

def de_delete(request,id):
    deparment = Deparment.objects.get(id=id)
    if request.method == 'POST':
        deparment.delete()
        return redirect('student')
    context = {
            'deparment':deparment
        }
    return render (request,'deperment/de_delete.html',context)


def de_update(request,id):
    student = Deparment.objects.get(id=id)
    form = DeparmentForm(instance= student)
    if request.method == 'POST':
        form = DeparmentForm(request.POST,instance= student)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    context = {
        'form':form,
        
    }
    return render (request,'deperment/de_update.html',context)


def de_student(request, id):

    deparment = Deparment.objects.get(id=id)

    students = Student.objects.filter(
        deparment=deparment
    )

    context = {
        'deparment': deparment,
        'students': students
    }

    return render(request, 'deperment/de_student.html', context)