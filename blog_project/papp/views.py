from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib import auth, messages
from .models import Post, Comment

# Create your views here.
def index(request):
    posts = Post.objects.all() #this needs to stay "posts" since the index is goning to keep plural number of posts but
    #when it goes to post page where only one post will show then it goes to "post"
    return render(request, 'index.html', {'posts' : posts})

def register(request):
    if request.method == 'POST':
       username = request.POST['username']
       email = request.POST['email']
       password = request.POST['password']
       password2 = request.POST['password2']

       if password == password2:
           if User.objects.filter(email = email).exists():
               messages.info(request, "Email already is in use!")
               return redirect('register')
           elif User.objects.filter(username=username).exists():
                messages.info(request, "Username already in use!")
                return redirect('register')
           else:
               user = User.objects.create_user(username=username, email=email, password=password)
               user.save();
               return redirect('login')
       else:
           messages.info('Password not the same!')
           return redirect('register')
    else:
        return render(request, 'register.html')
    
    
def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        User = auth.authenticate(username= username, password=password)

        if User is not None:
            auth.login(request, User)
            return redirect('/')
        else:
            messages.info(request, 'Credentials Invalid!')
            return redirect('login')
    else:
        return render(request, 'login.html')

def logout(request):
    auth.logout(request)
    return redirect('/')


def post(request, pk):
    post = Post.objects.get(id=pk)
    comments = Comment.objects.filter(post = post)
    if request.method == 'POST':
        body = request.POST.get('body')

        return redirect('post')
    return render(request, 'post.html', {'post' : post, 'comments' : comments})

def create_post(request):
    if request.method == 'POST':
        title = request.POST['title']
        body = request.POST['body']

        Post.objects.create(
            user = request.user,
            title = title,
            body = body
        )
        print(request.user)
        return redirect('index')
    return render(request, 'create_post.html')

def edit_post(request, pk):
    post = Post.objects.get(id = pk)

    if request.method == 'POST':
     post.title = request.POST['title']
     post.body = request.POST['body']

     post.save()
     return redirect('index')
    return render(request, 'edit_post.html', {'post' : post})

def delete(request, pk):
    post = Post.objects.get(id = pk)

    post.delete()
    return redirect('index')

def comment(request, pk):
    post = Post.objects.get(id = pk)

    if request.method == 'POST':
        body = request.POST.get('body')

        Comment.objects.create(
            post = post,
            user = request.user,
            body = body
        )

    return redirect('post', pk = post.id)

# def comment(request):
#     if request.method == 'POST':
#         body = request.POST['body']

#         Post.objects.create(
#             body = body
#         )
#     return redirect('post')

     