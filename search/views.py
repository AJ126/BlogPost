from django.shortcuts import render
from . models import Search

def search_view(request):
    query = request.GET.get("q",None)
    user = None
    if request.user.is_authenticated:
        user=request.user
    if query is not None:

        Search.objects.create(user=user,query=query)

    context = {"query":query}
    return render(request,"searches/view.html",context)
