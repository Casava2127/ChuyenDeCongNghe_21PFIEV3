from django.http import HttpResponse, HttpResponseNotFound, Http404
import datetime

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

