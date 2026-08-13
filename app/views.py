from django.shortcuts import render,redirect
from . forms import Registration,EntryForm
from . models import Entry
from django.contrib.auth.models import User




def Home(request):
    return render(request,"home.html")



def PostBlog(request):
    if request.method=="POST":
        post = EntryForm(request.POST or None,request.FILES or None)
        if post.is_valid():
            obj = post.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect("/")
    else:
        post = EntryForm()
    return render(request,"post.html",{"post":post})





def Detail(request):
    read = Entry.objects.all()
    read_1 = User.objects.all()
    context = {"read":read,"read_1":read_1}
    return render(request,"detail.html",context)




def Update(request,id):
    edit = Entry.objects.get(id=id)
    upd = EntryForm(request.POST or None,request.FILES or None,instance=edit)
    if upd.is_valid():
        upd.save()
        return redirect("/")
    context = {
        "update":upd
    }
    return render(request,"update.html",context)


def Destroy(request,id):
    delete = Entry.objects.get(id=id)
    delete.delete()
    return redirect("/")

def Fp(request):
    return render(request,"fp.html")


def SignUp(request):
    if request.method=="POST":
        form = Registration(request.POST)

        if form.is_valid():
            form.save()
            return redirect("/")
    else:
        form = Registration()
    return render(request,"signup.html",{"form":form})

def Lt(request):
    return render(request,"lt.html")
    