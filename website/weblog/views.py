from django.shortcuts import render


def index(request):
    template_name = "weblog/index.html"
    return render(request, template_name)


def list(request):
    template_name = "weblog/list.html"
    return render(request, template_name)
