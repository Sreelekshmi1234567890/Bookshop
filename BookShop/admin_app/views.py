import datetime
from django.shortcuts import render,redirect
from admin_app.models import CategoryDB,BookDB
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError
from webapp.models import ContactDB

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

from django.contrib import messages
# Create your views here.
def index_page(request):
    cat= CategoryDB.objects.count()
    book = BookDB.objects.count()
    date = datetime.datetime.now()
    return render(request, "index.html", {'cat': cat, 'book':book, 'date':date})

def add_category(request):
    return render(request, "Add_Categories.html")

def save_category(request):
    if request.method =="POST":
        CATEGORY_NAME =request.POST.get('c_name')
        DESCRIPTION = request.POST.get('c_description')
        COVER_IMAGE = request.FILES['c_image']
        obj= CategoryDB(Category_Name=CATEGORY_NAME, Description=DESCRIPTION, Cover_Image=COVER_IMAGE)
        obj.save()
        messages.success(request, "Category Saved Successfully..!")
        return redirect(add_category)

def display_category_data(request):
    data  =CategoryDB.objects.all()
    return render(request, "Display_Categories.html", {'data':data})

def edit_category_data(request,category_id):
    category =CategoryDB.objects.get(id=category_id)
    return render(request, "Edit_Category_Data.html",{'category':category})

def update_category_data(request,C_id):
    if request.method == "POST":
        CATEGORY_NAME = request.POST.get('c_name')
        DESCRIPTION = request.POST.get('c_description')
        try:
            COVER_IMAGE =request.FILES['c_image']
            fs = FileSystemStorage()
            file =fs.save(COVER_IMAGE.name,COVER_IMAGE)
        except MultiValueDictKeyError:
            file = CategoryDB.objects.get(id=C_id).Cover_Image
        CategoryDB.objects.filter(id=C_id).update(Category_Name=CATEGORY_NAME, Description=DESCRIPTION, Cover_Image=file)
        messages.success(request, "Category Updated...!")
        return redirect(display_category_data)

def delete_category_data(request,ctgry_id):
    data = CategoryDB.objects.filter(id=ctgry_id)
    data.delete()
    messages.error(request, "Category Details Deleted...!")
    return redirect(display_category_data)

def add_books(request):
    category = CategoryDB.objects.all()
    return render(request, "Add_Book.html",{'category':category})

def save_books_data(request):
    if request.method == "POST":
        BOOK_TITLE =request.POST.get('b_title')
        AUTHER_NAME =request.POST.get('auth_name')
        BOOK_CATEGORY=request.POST.get('b_category')
        BOOK_PRICE =request.POST.get('b_price')
        PUBLISHER_NAME =request.POST.get('p_name')
        BOOK_DESCRIPTION =request.POST.get('b_description')
        BOOK_IMAGE =request.FILES['b_image']
        obj = BookDB(Book_Title=BOOK_TITLE, Author_Name=AUTHER_NAME, Book_Category=BOOK_CATEGORY, Book_Price=BOOK_PRICE, Publisher_Name=PUBLISHER_NAME, Book_Description=BOOK_DESCRIPTION, Book_Image=BOOK_IMAGE)
        obj.save()
        messages.success(request, "New Book Saved Successfully..!")
        return redirect(add_books)

def display_book_data(request):
    data =BookDB.objects.all()
    return render(request, "Display_Books.html", {'data':data})

def edit_book_data(request,book_id):
    book =BookDB.objects.get(id=book_id)
    categories =CategoryDB.objects.all()
    return render(request, "Edit_Book_Data.html",{'book':book, 'categories':categories})

def update_book_data(request,B_id):
    if request.method == "POST":
        BOOK_TITLE = request.POST.get('b_title')
        AUTHER_NAME = request.POST.get('auth_name')
        BOOK_CATEGORY = request.POST.get('b_category')
        BOOK_PRICE = request.POST.get('b_price')
        PUBLISHER_NAME = request.POST.get('p_name')
        BOOK_DESCRIPTION = request.POST.get('b_description')
        try:
            BOOK_IMAGE = request.FILES['b_image']
            fs = FileSystemStorage()
            files =fs.save(BOOK_IMAGE.name,BOOK_IMAGE)
        except MultiValueDictKeyError:
            files = BookDB.objects.get(id=B_id).Book_Image
        BookDB.objects.filter(id=B_id).update(Book_Title=BOOK_TITLE, Author_Name=AUTHER_NAME, Book_Category=BOOK_CATEGORY, Book_Price=BOOK_PRICE, Publisher_Name=PUBLISHER_NAME, Book_Description=BOOK_DESCRIPTION, Book_Image=files)
        messages.success(request, "Book Details Updated...!")
        return redirect(display_book_data)

def delete_book_data(request,bk_id):
    data=BookDB.objects.filter(id=bk_id)
    data.delete()
    messages.error(request, "Book Deleted...!")
    return redirect(display_book_data)

def admin_login_page(request):
    return render(request, "Admin_Login.html")
def admin_login(request):
    if request.method == "POST":
        UN = request.POST.get('username')
        PW = request.POST.get('password')
        if User.objects.filter(username__contains=UN).exists():
            data = authenticate(username=UN, password=PW)
            if data is not None:
                login(request, data)
                request.session['username'] =UN
                request.session['password'] =PW
                messages.success(request, "Welcome Admin")
                return redirect(index_page)
            else:
                messages.error(request,"Username and Password does not Match")
                return redirect(admin_login_page)
        else:
            messages.error(request, "Admin does not Exist ")
            return redirect(admin_login_page)
def admin_logout(request):
    del request.session['username']
    del request.session['password']
    messages.success(request, "Admin Logout Successfully ")
    return redirect(admin_login_page)
def view_messages(request):
    data = ContactDB.objects.all()
    return render(request, "View_Messages.html",{'data':data})

def delete_message_data(request,msg_id):
    data = ContactDB.objects.filter(id=msg_id)
    data.delete()
    return redirect(view_messages)



