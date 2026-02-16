from django.shortcuts import render, redirect
from urllib import request
from django.http import HttpResponse
from .models import *
from django.contrib.auth.models import User, auth
from django.contrib.auth.decorators import login_required
from .forms import *
# Create your views here.


@login_required(login_url='/welcome/')
def homefn(request):
    posts = Post.objects.select_related('user', 'user__profile').all()
    profiles = profile.objects.select_related('user').all()

    return render(request, 'home.html', {
        'posts': posts,
        'profiles': profiles
    })


def register_fn(request):
    if request.method == "POST":
        fname = request.POST.get('first_name')
        lname = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        if password1 == password2:
            if User.objects.filter(username=username).exists():
                return render(request, 'register.html', {'msg': 'user already exists'})
            else:
                User.objects.create_user(
                    username=username,
                    email=email,
                    password=password1,
                    first_name=fname,
                    last_name=lname
                )

                return redirect('/')
        else:
            return render(request, 'register.html', {'msg': 'password not matching'})
    return render(request, 'register.html')


def login_fn(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = auth.authenticate(username=username, password=password)
        if user:
            auth.login(request, user)
            return redirect('/home')
        else:
            return render(request, 'login.html', {'msg': 'invalid credentials'})
    return render(request, 'login.html')


def logout_fn(request):
    auth.logout(request)
    return redirect('/welcome')


def welcome_fn(request):

    return render(request, 'welcome.html')


@login_required(login_url='/welcome/')
def addpostfn(request):
    if request.method == "POST":
        f = PostForm(request.POST, request.FILES)
        if f.is_valid():
            obj = f.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect('/home')
    else:
        f = PostForm()
    return render(request, 'addpost.html', {'form': f})


@login_required(login_url='/welcome/')
def profilefn(request):
    if profile.objects.filter(user=request.user).exists():
        posts = Post.objects.filter(user=request.user)

        return render(request, 'profile.html', {'posts': posts})
    else:
        return redirect('/addprofile')


def addprofile(request):
    if request.method == "POST":
        f = ProfileForm(request.POST, request.FILES)
        if f.is_valid():
            obj = f.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect('/home')
    else:
        f = ProfileForm()
    return render(request, 'addprofile.html', {'form': f})


@login_required(login_url='/welcome/')
def editprofilefn(request, id):
    x = profile.objects.get(id=id)

    if request.method == "POST":
        f = ProfileForm(request.POST, request.FILES, instance=x)
        if f.is_valid():
            obj = f.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect('/home')
    else:

        f = ProfileForm(instance=x)

    return render(request, 'editprofile.html', {'form': f})


def cmtviewfn(request, id):
    post = Post.objects.get(id=id)
    comments = Comment.objects.filter(post=id)

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.post = Post.objects.get(id=id)
            comment.save()
            return redirect('cmtview', id=id)
    else:
        form = CommentForm()

    return render(
        request,
        'comment.html',
        {
            'post': post,
            'c': comments,
            'form': form
        }
    )


# def addcmt(request, id):
#     if request.method == "POST":
#         c = CommentForm(request.POST)
#         if c.is_valid():
#             a = c.save(commit=False)
#             a.user = request.user
#             a.post = Post.objects.get(id=request.POST.get('post'))
#             a.save()
#             return redirect('comment', id=id)
#     else:
#         c = CommentForm()
#     return render(request, 'addcmt.html', {'form': c})
def otherprofile(request, id):
    prof = profile.objects.get(id=id)
    # here not use user = id because user is user is a ForeignKey, so Django expects:a User object OR user_id=id
    post = Post.objects.filter(user=prof.user)
    return render(request, 'otherprofile.html', {'prof': prof, 'post': post})
