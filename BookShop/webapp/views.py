from django.shortcuts import render,redirect
from admin_app.models import CategoryDB,BookDB
from webapp.models import RegisterDB,ContactDB,CartDB,OrderDB
from django.contrib import messages
import razorpay

# Create your views here.
def home_page(request):
    categories = CategoryDB.objects.all()
    cart_total=0
    uname=request.session.get('Name')
    if uname:
        cart_total=CartDB.objects.filter(User_Name=uname).count()
    return render(request, "Home_Page.html", {'categories':categories,'cart_total':cart_total})
def about_page(request):
    categories = CategoryDB.objects.all()
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDB.objects.filter(User_Name=uname).count()
    return render(request, "About_Page.html", {'categories':categories,'cart_total':cart_total})
def contact_us_page(request):
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDB.objects.filter(User_Name=uname).count()
    categories = CategoryDB.objects.all()
    return render(request, "Contact_Us.html", {'categories':categories,'cart_total':cart_total})
def popular_books_page(request):
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDB.objects.filter(User_Name=uname).count()
    categories = CategoryDB.objects.all()
    books = BookDB.objects.all()
    return render(request, "Popular_Books.html", {'books':books, 'categories':categories,'cart_total':cart_total})
def filtered_books(request, book_category):
    books = BookDB.objects.filter(Book_Category=book_category)
    categories = CategoryDB.objects.all()
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDB.objects.filter(User_Name=uname).count()
    return render(request, "Filtered_Books.html", {'books':books, 'categories':categories,'cart_total':cart_total})
def single_book(request, book_id):
    categories = CategoryDB.objects.all()
    book = BookDB.objects.get(id=book_id)
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDB.objects.filter(User_Name=uname).count()
    return render(request, "Single_Book.html", {'book':book, 'categories':categories,'cart_total':cart_total})
def register_page(request):
    return render(request, "Register.html")
def save_user(request):
    if request.method== "POST":
        USER_NAME =request.POST.get('username')
        PASSWORD =request.POST.get('password')
        CONFIRM_PASSWORD =request.POST.get('c_password')
        EMAIL =request.POST.get('email')
        obj =RegisterDB(Name=USER_NAME, Password=PASSWORD, Conform_Password=CONFIRM_PASSWORD, Email=EMAIL)
        if RegisterDB.objects.filter(Name=USER_NAME).exists():
            #Alert-Username already exist...!
            messages.warning(request, "User Already Exists...!")
            return redirect(register_page)
        elif RegisterDB.objects.filter(Email=EMAIL).exists():
            # Alert-Email already exist..!
            messages.warning(request, "Email Id Already Exists...!")
            return redirect(register_page)
        else:
            obj.save()
            return redirect(login_page)
def login_page(request):
    return render(request, "Login.html")
def user_login(request):
    if request.method =="POST":
        UN = request.POST.get('username')
        PW = request.POST.get('password')
        if RegisterDB.objects.filter(Name=UN, Password=PW).exists():
            request.session['Name'] = UN
            request.session['Password'] = PW
            return redirect(home_page)
        else:
            return redirect(login_page)
    else:
        return redirect(login_page)
def user_logout(request):
    del request.session['Name']
    del request.session['Password']
    return redirect(home_page)

def contact_us_save(request):
    if request.method =="POST":
        NAME =request.POST.get('u_name')
        EMAIL =request.POST.get('u_email')
        SUBJECT =request.POST.get('u_subject')
        MESSAGE =request.POST.get('u_message')
        obj= ContactDB(Name=NAME,Email=EMAIL, Subject=SUBJECT, Message=MESSAGE)
        obj.save()
        return redirect(contact_us_page)

def checkout_page(request):
    categories = CategoryDB.objects.all()
    books = CartDB.objects.filter(User_Name=request.session['Name'])
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDB.objects.filter(User_Name=uname).count()
    # Calculating total amount
    sub_total = 0
    delivery_charge = 0
    total_amount = 0
    for i in books:
        sub_total += i.Total_Price
        if sub_total > 500:
            delivery_charge = 50
        else:
            delivery_charge = 100
        total_amount = sub_total + delivery_charge
    return render(request,"Checkout_Page.html", {'categories':categories,'books':books,
                                        'cart_total':cart_total,'sub_total':sub_total,
                                        'delivery_charge':delivery_charge,'total_amount':total_amount})

def cart_page(request):
    books= CartDB.objects.filter(User_Name=request.session['Name'])
    categories = CategoryDB.objects.all()
    cart_total= 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDB.objects.filter(User_Name=uname).count()
    #Calculating total amount

    sub_total=0
    delivery_charge=0
    total_amount=0
    for i in books:
        sub_total += i.Total_Price
        if sub_total > 500:
            delivery_charge=50
        else:
            delivery_charge= 100
        total_amount= sub_total + delivery_charge
    return render(request,"Cart.html", {'categories':categories, 'books':books,
                                        'cart_total':cart_total,'sub_total':sub_total,
                                        'delivery_charge':delivery_charge,'total_amount':total_amount})

def add_to_cart(request):
    if request.method=="POST":
        USER_NAME=request.POST.get('username')
        BOOK_NAME=request.POST.get('b_name')
        QUANTITY=int(request.POST.get('quantity'))
        PRICE=int(request.POST.get('price'))
        TOTAL_PRICE=int(request.POST.get('total'))
        book=BookDB.objects.filter(Book_Title=BOOK_NAME).first()
        img=book.Book_Image if book else None
        obj= CartDB(User_Name=USER_NAME, Book_Name=BOOK_NAME,
                    Quantity=QUANTITY, Price=PRICE,
                    Total_Price=TOTAL_PRICE,Book_Image=img)
        obj.save()
        return redirect(home_page)

def remove_cart_item(request,del_id):
    data=CartDB.objects.filter(id=del_id)
    data.delete()
    return redirect(cart_page)

def check_out_save(request):
    if request.method=="POST":
        FIRST_NAME=request.POST.get('First_Name')
        LAST_NAME=request.POST.get('Last_Name')
        ADDRESS=request.POST.get('Address')
        PLACE=request.POST.get('Place')
        POSTCODE=request.POST.get('Post_Code')
        PHONE= request.POST.get('Phone')
        EMAIL=request.POST.get('Email')
        TOTAL_PRICE = request.POST.get('Total')
        obj = OrderDB(First_Name=FIRST_NAME, Last_Name=LAST_NAME,
                  Address=ADDRESS, Place=PLACE,Post_Code=POSTCODE,
                  Phone=PHONE,Email=EMAIL,Total_Price=TOTAL_PRICE)
        obj.save()
        return redirect(checkout_page)
    books= CartDB.objects.filter(User_Name=request.session['Name'])
    sub_total=0
    delivery_charge=0
    total_amount=0
    for i in books:
        sub_total += i.Total_Price
        if sub_total > 500:
            delivery_charge=50
        else:
            delivery_charge= 100
        total_amount= sub_total + delivery_charge
        return render(request, "Payment_Page.html", {'books':books,'sub_total': sub_total,
                                             'delivery_charge': delivery_charge, 'total_amount': total_amount})
def payment_page(request):
    categories = CategoryDB.objects.all()
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDB.objects.filter(User_Name=uname).count()
        #Adding details for payment
        # Retrieve the data from OrderDB with the specified ID

        customer= OrderDB.objects.order_by('-id').first()
        #Get the amount of the specified customer
        payy = customer.Total_Price
        amount= int(payy*100)
        payy_str= str(amount)

        if request.method == "POST":
            order_currency= 'INR'
            client = razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT', 'VjHNO5zKeKxz8PYe7VnzwxMR'))
            payment= client.order.create({'amount':amount, 'currency':order_currency})
    return render(request, "Payment_Page.html", {'categories':categories,
                                                 'cart_total':cart_total, 'payy':payy, 'payy_str':payy_str })
