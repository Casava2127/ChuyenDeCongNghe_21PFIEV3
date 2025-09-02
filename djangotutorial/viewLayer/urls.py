from django.urls import path
from . import views
from django.views.generic import TemplateView
from .views import async_page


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

    path("time/", views.current_datetime, name="current_datetime"),
    path("check/", views.my_view, name="my_view"),
    path("poll/<int:poll_id>/", views.poll_detail, name="poll_detail"),
    path("hello/", views.hello_view, name="hello"),
    path("old/", views.old_page, name="old"),
    path("django/", views.external_redirect, name="external"),
    path("book/<int:book_id>/", views.book_detail, name="book_detail"),

    path("about/", TemplateView.as_view(template_name="viewLayer/about.html"), name="about"),
    path("async/", async_page, name="async"),

]
