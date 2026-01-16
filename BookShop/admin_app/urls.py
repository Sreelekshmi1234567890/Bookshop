from django.urls import path
from admin_app import views

urlpatterns = [
    path('Index_Page',views.index_page,name="Index_Page"),
    path('Add_Category/',views.add_category, name="Add_Category"),
    path('Save_Category/',views.save_category, name="Save_Category"),
    path('Display_Category_Details/',views.display_category_data, name="Display_Category_Details"),
    path('Edit_Category_Details/<int:category_id>/',views.edit_category_data, name="Edit_Category_Details"),
    path('Update_Category_Details/<int:C_id>/',views.update_category_data,name="Update_Category_Details"),
    path('Delete_Category_Details/<int:ctgry_id>/',views.delete_category_data,name="Delete_Category_Details"),

    path('Add_Book/', views.add_books, name="Add_Book"),
    path('Save_Book/', views.save_books_data, name="Save_Book"),
    path('Display_Book_Details/', views.display_book_data, name="Display_Book_Details"),
    path('Edit_Book_Details/<int:book_id>/',views.edit_book_data, name="Edit_Book_Details"),
    path('Update_Book_Details/<int:B_id>/',views.update_book_data,name="Update_Book_Details"),
    path('Delete_Book_Details/<int:bk_id>/',views.delete_book_data,name="Delete_Book_Details"),

    path('',views.admin_login_page,name="Admin_Login"),
    path('Admin_Login_Check/', views.admin_login, name="Admin_Login_Check"),
    path('Admin_Logout/',views.admin_logout, name="Admin_Logout"),

    path('View_Messages/',views.view_messages, name="View_Messages"),
    path('Delete_Messages/<int:msg_id>/', views.delete_message_data, name="Delete_Messages"),

]