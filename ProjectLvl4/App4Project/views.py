from django.shortcuts import render

# Create your views here.
def index(request):
    context_dict = {'text':'hello world', 'number': 100}
    return render(request,'App4Project/index.html', context_dict)

def other(request):
    return render(request,'App4Project/other.html')

def relative(request):
    return render(request,'App4Project/relative.html')