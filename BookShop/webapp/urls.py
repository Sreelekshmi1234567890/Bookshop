from tkinter.font import names

from django.urls import path
from webapp import views

urlpatterns = [
    path('Home_Page/',views.home_page, name="Home_Page"),
    path('About_Page/', views.about_page, name="About_Page"),
    path('Contact_Page/', views.contact_us_page, name="Contact_Page"),
    path('Popular_Books_Page/', views.popular_books_page, name="Popular_Books_Page"),
    path('Filtered_Books/<book_category>/',views.filtered_books, name="Filtered_Books"),
    path('Single_Book_Details/<book_id>/', views.single_book, name="Single_Book_Details"),

    path('Register_Page/', views.register_page, name="Register_Page"),
    path('Save_User/',views.save_user, name="Save_User"),

    path('Login_Page/', views.login_page, name="Login_Page"),
    path('Login/',views.user_login,name="Login"),
    path('Logout/', views.user_logout, name="Logout"),

    path('Contact_Us_Save/',views.contact_us_save, name="Contact_Us_Save"),
    path('Cart_Page/',views.cart_page, name="Cart_Page"),
    path('Checkout_Page/', views.checkout_page, name="Checkout_Page"),
    path('Add_To_Cart/',views.add_to_cart, name="Add_To_Cart"),
    path('Remove_Cart_Item/<int:del_id>/',views.remove_cart_item,name="Remove_Cart_Item"),
    path('Save_Check_Out/', views.check_out_save, name="Save_Check_Out"),
    path('Payment_Page/',views.payment_page, name="Payment_Page")

]