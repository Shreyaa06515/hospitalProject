from django.http import HttpResponse
from django.shortcuts import render,redirect
from .models import *
from django.core.mail import send_mail
from django.conf import settings
import razorpay
from django.views.decorators.csrf import csrf_exempt
import smtplib

# Create your views here.
def about(request):
    a = Doctor.objects.all
    return render(request,"about.html",{"a":a})

def appointment(request):
    data = Appointment.objects.all
    if request.POST:
        n = request.POST['name']
        e = request.POST['email']
        da = request.POST['date']
        t = request.POST['time']
        c = request.POST['contact']
        object = Appointment(name=n, email=e, date=da, time=t,contact=c)
        object.save()
        return redirect("/a_show")
    return render(request,"appointment.html",{"data":data})

def a_show(request):
    data = Appointment.objects.all
    return render(request, "/a_show.html", {"data": data})

def a_update(request, id):
    data = Appointment.objects.get(id=id)
    if request.POST:
        n = request.POST["name"]
        e = request.POST["email"]
        da = request.POST["date"]
        t = request.POST["time"]
        c = request.POST["contact"]
        object = Appointment(name=n, email=e,date=da, time=t, contact=c, id=id)
        object.save()
        return redirect("/a_show")
    return render(request, "/a_update.html", {'data': data})

def a_delete(request, id):
    data = Appointment.objects.get(id=id).delete()
    return redirect("/a_show")

def blog(request):
    i = Blog.objects.all
    if request.POST:
        i = request.POST['image']
        a = request.POST['about']
        d = request.POST['detail']
        s = request.POST['smallimage']
        n = request.POST['name']
        object = Blog(image=i,about=a,detail=d,smallimage=s,name=n)
        object.save()
        return redirect("/#")
    return render(request,"blog.html",{"i":i})

def contact(request):
    if request.POST:
        n=request.POST['name']
        e= request.POST['email']
        s=request.POST['subject']
        m= request.POST['message']
        object=Contact(name=n,email=e,subject=s,message=m)
        object.save()
        return redirect("/c_show")
    return render(request,"contact.html")

def c_show(request):
    data = Contact.objects.all
    return render(request, "/c_show.html", {"data": data})

def c_update(request, id):
    data = Contact.objects.get(id=id)
    if request.POST:
        n = request.POST["name"]
        e = request.POST["email"]
        s = request.POST["subject"]
        m = request.POST["message"]
        obj = Contact(name=n, email=e, subject=s, message=m, id=id)
        obj.save()
        return redirect("/c_show")
    return render(request, "/c_update.html", {'data': data})

def c_delete(request, id):
    data = Contact.objects.get(id=id).delete()
    return redirect("/c_show")

def detail(request):
    data5 = Blogdetail.objects.all
    a = Doctor.objects.all().order_by('-id')
    return render(request,"detail.html",{"data5":data5,"a":a})

def index(request):
    data5 =Testimonial.objects.all
    data3 =Review.objects.all
    a = Doctor.objects.all
    i = Blog.objects.all
    data1 = Service.objects.all
    data = Contact.objects.all
    data2 = Price.objects.all
    return render(request,"index.html",{"data":data,"data1":data1,"a":a,"i":i,"data2":data2,"data3":data3,"data5":data5})

def price(request):
    a = Doctor.objects.all
    data2 = Price.objects.all
    if request.POST:
        i = request.POST['image']
        p1 = request.POST['program']
        p = request.POST['price']
        d = request.POST['description']
        object = Doctor(image=i,program=p1,price=p,description=d)
        object.save()
        return redirect("/#")
    return render(request,"price.html",{"a":a,"data2":data2})

def search(request):
    a = Doctor.objects.all
    return render(request,"search.html",{"a":a})

def service(request):
    if request.POST:
        i = request.POST['image']
        s= request.POST['service']
        d= request.POST['detail']
        object=Service(image=i,service=s,detail=d)
        object.save()
        return redirect("/#")
    data3 = Review.objects.all
    return render(request,"service.html",{"data3":data3})

def team(request):
    a = Doctor.objects.all
    if request.POST:
        i = request.POST['image']
        n = request.POST['name']
        s = request.POST['specialist']
        d = request.POST['detail']
        object = Doctor(image=i,name=n,specialist=s,detail=d)
        object.save()
        return redirect("/#")
    return render(request,"team.html",{"a":a})

def testimonial(request):
    data3 = Review.objects.all
    if request.POST:
        n=request.POST['name']
        i= request.POST['image']
        d= request.POST['detail']
        p= request.POST['profession']
        object=Testimonial(name=n,image=i,detail=d,profession=p)
        object.save()
        return redirect("/#")
    return render(request ,"testimonial.html",{"data3":data3})

def prescription(request, id):
    data = Appointment.objects.get(id=id)
    if request.POST:
        p = request.POST["p"]
        n = request.POST["name"]
        e = request.POST["email"]
        da = request.POST["date"]
        t = request.POST["time"]
        c = request.POST["contact"]
        object = Prescription(p=p, name=n, email=e,date=da, time=t, contact=c)
        object.save()
        return redirect('/#')
    return render(request, 'prescription.html', {"data": data})

def prescription_show(request):
    data = Prescription.objects.all()
    return render(request, "medinova/prescription_show.html", {"data": data})

def Newsletter(request):
    if request.POST:
        e = request.POST['email']
        obj = Newsletter(email=e)
        obj.save()
        subject = 'Thank you for registering to our site'
        message = 'you will be notified about any new updates or any new functionalities that will be added in the future.'
    email_from = settings.EMAIL_HOST_USER
    recipient_list = ['shreyamistri11@gmail.com',e]
    send_mail(subject, message, email_from, recipient_list)
    return redirect('/#')

def signup(request):
    if request.POST:
        n = request.POST['name']
        e = request.POST['email']
        p = request.POST['password']
        obj = Sign_up(name=n, email=e, password=p)
        obj.save()
        return redirect('/login')
    return render(request, "signup.html")

def login(request):
    if request.session.get("is_login"):
        return redirect('/')  # Redirect to homepage if already logged in
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        count = Sign_up.objects.filter(email=email, password=password).count()
        if count > 0:
            # If login credentials are valid, set session variables and redirect to homepage
            # user = Sign.objects.filter(email=email, password=password).first()
            request.session['is_login'] = True
            request.session['user_id'] = Sign_up.objects.values('id').filter(email=email, password=password)[0]['id']
            request.session['uname'] = Sign_up.objects.values('name').filter(email=email, password=password)[0]['name']
            request.session['email'] = email
            # request.session['name'] = user.name
            return redirect('/appointment')
    return render(request, "login.html")

# def logout(request):
#     del request.session['is_login']
#     return redirect('/#')
def logout(request):
    if request.session.get('is_login'):
        del request.session['is_login']  # Remove is_login session variable
    return redirect('/#')

def forget_password(request):
    if request.POST:
        e = request.POST['email']
        count = Sign_up.objects.filter(email=e).count()
        data = Sign_up.objects.get(email=e)
        if count > 0:
            subject = 'Thank you for registering to our site'
            message = 'Your Password is:' + data.password
            email_from = settings.EMAIL_HOST_USER
            recipient_list = ['shreyamistri11@gmail.com', e]
            send_mail(subject, message, email_from, recipient_list)
        return redirect('/#')
    return render(request, "/Forget_Password.html")

def d_signup(request):
    if request.POST:
        n = request.POST['name']
        e = request.POST['email']
        p = request.POST['password']
        obj = Sign(name=n, email=e, password=p)
        obj.save()
        return redirect('/d_login')
    return render(request, "d_signup.html")

def d_login(request):
    if request.session.get("islogin"):
        return redirect('/')
    return render(request, "d_login.html")

def d_index(request):
    a = Doctor.objects.all
    data = Appointment.objects.all
    return render(request, "d_index.html", {"a": a, "data": data})

def payment_process(request):
    # Razorpay KeyId and key Secret
    key_id = 'rzp_test_PvM4GxK9MYlCUc'
    key_secret = 'WzsOTRAU4l3oAA1CS7jlVS5E'
    amount = int("100") * 100  # Your Amount
    client = razorpay.Client(auth=(key_id, key_secret))

    data = {

        'amount': amount,
        'currency': 'INR',
        "receipt": "Product Fee",
        "notes": {
            'name': 'Kush',
            'payment_for': 'Product Fee'
        }
    }
    id = request.session.get('user_id')
    result = Sign.objects.get(pk=id)
    payment = client.order.create(data=data)
    context = {'payment': payment, 'result': result}
    return render(request, 'medinova/payment_process.html', context)


@csrf_exempt
def success(request):
    context = {}
    return render(request, 'medinova/success.html', context)


