from django.http import HttpResponse, HttpResponseNotFound, Http404
import datetime
from django.shortcuts import get_object_or_404
from .models import Book
from django.shortcuts import render
from django.shortcuts import redirect
from django.views.generic import TemplateView

import asyncio
from django.views import View

def special_case_2003(request):
    return HttpResponse("This is a special case for 2003!")


def year_archive(request, year):
    return HttpResponse(f"Articles from year {year}")


def month_archive(request, year, month):
    return HttpResponse(f"Articles from {year}/{month}")


def article_detail(request, year, month, slug):
    return HttpResponse(f"Detail of article '{slug}' from {year}/{month}")


def page(request, num):
    return HttpResponse(f"Page number {num}")


def contact(request):
    return HttpResponse("Contact page")




# View đơn giản: trả về ngày giờ hiện tại
def current_datetime(request):
    now = datetime.datetime.now()
    html = f"<html lang='en'><body>It is now {now}.</body></html>"
    return HttpResponse(html)


# View trả về lỗi 404 hoặc trang hợp lệ
def my_view(request):
    foo = False  # giả lập điều kiện
    if foo:
        return HttpResponseNotFound("<h1>Page not found</h1>")
    else:
        return HttpResponse("<h1>Page was found</h1>")


# View sử dụng Http404
def poll_detail(request, poll_id):
    # chưa có model Poll nên mình giả lập
    fake_polls = {1: "Poll A", 2: "Poll B"}
    if poll_id not in fake_polls:
        raise Http404("Poll does not exist")
    return HttpResponse(f"<h1>{fake_polls[poll_id]}</h1>")





def hello_view(request):
    return render(
        request,
        "viewLayer/hello.html",
        {"name": "Django Student"},
        content_type="text/html"
    )


def old_page(request):
    # Chuyển hướng sang view hello_view
    return redirect("hello")  

def external_redirect(request):
    # Chuyển hướng sang một trang ngoài
    return redirect("https://www.djangoproject.com/")





def book_detail(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    return HttpResponse(f"Book title: {book.title}")


class AboutView(TemplateView):
    template_name = "about.html"

class SimpleHeadView(View):
    def get(self, request, *args, **kwargs):
        return HttpResponse("Trang GET: Nội dung bình thường.")

    def head(self, request, *args, **kwargs):
        response = HttpResponse()
        response["Last-Modified"] = datetime.datetime.now().strftime(
            "%a, %d %b %Y %H:%M:%S GMT"
        )
        return response
    
class AsyncView(View):
    async def get(self, request, *args, **kwargs):
        await asyncio.sleep(1)  # giả lập xử lý lâu
        return HttpResponse("Xin chào async world!")
def async_page(request):
    return HttpResponse("This is the async page inside viewLayer app!")
