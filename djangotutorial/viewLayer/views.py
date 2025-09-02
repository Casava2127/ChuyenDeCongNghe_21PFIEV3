from django.http import HttpResponse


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
