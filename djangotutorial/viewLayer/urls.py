from django.urls import path
from . import views

urlpatterns = [
    # ví dụ đặc biệt cho 2003
    path("articles/2003/", views.special_case_2003),

    # các năm
    path("articles/<int:year>/", views.year_archive),

    # năm + tháng
    path("articles/<int:year>/<int:month>/", views.month_archive),

    # chi tiết bài viết
    path("articles/<int:year>/<int:month>/<slug:slug>/", views.article_detail),

    # ví dụ thêm: trang số
    path("page<int:num>/", views.page),

    # trang contact
    path("contact/", views.contact),
]
