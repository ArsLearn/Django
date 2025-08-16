from django.shortcuts import render


def index(request):
    template_name = "main/index.html"
    return render(request, template_name)


def about(request):
    template_name = "main/about.html"
    return render(request, template_name)
