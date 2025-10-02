from django.shortcuts import render, redirect, HttpResponse
from django.contrib.auth.hashers import check_password, make_password
from .models import Account, User
from django.db import IntegrityError


from django.http import JsonResponse


from functools import wraps
# Create your views here.


def custom_login_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.session.get('user_id'):
            return view_func(request, *args, **kwargs)
        else:
            return redirect('')  # redirect to login page
    return wrapper

def viewLogout(request):
    request.session.flush()  # removes all session data
    return redirect('login')

def viewLogin(request):

    message = ""
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user = Account.objects.get(username = username)

            if check_password(password, user.password):
                request.session['user_id'] = user.id
                return redirect("home")
            else:
                message = "Wrong password"
        except Account.DoesNotExist:
            message = "Wrong Username"
    return render(request, "login.html", {"message":message})

def Register(request):
    message = ""

    if request.method == "POST":
        fullname = request.POST.get("fullname")
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:

            hashed_pass = make_password(password)

            user = Account(fullname=fullname, username = username, password=hashed_pass)

            user.save()
            message="Account created successfully"
        except IntegrityError:
            message="Username Already Exist!"
        except Exception as e:
            message = f"An Error Occured: {e}"
        


    return render(request, "register.html", {"message": message})




@custom_login_required
def Home(request):

    message = ""

    allusers = []

    try: 
        allusers = User.objects.all()
    except Exception as e:
        e

    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        gender = request.POST.get("gender")
        status = request.POST.get("status")

        try:
            if fullname and email and gender and status:
                user = User(fullname=fullname, email=email, gender=gender, status=status)
                user.save()
                message = "Successfully added user!"
            else:
                message = "All field must be validated"
        except Exception as e:
            message = f"Something error occured {e}"


    return render(request, "home.html", {"message":message, "users":allusers})





##edit

def getEdit(request, id):

    try:
        users = User.objects.get(id = id)
        return render(request, "edit.html", {"user": users})
    except Exception as e:
        message = f"theres an error"
        return render(request, "edit.html", {"message": message})
    
#delete

def getDelete(request, id):

    try:
        users = User.objects.get(id = id)
        users.delete()
        return redirect("home")
    except Exception as e:
        message = f"theres an error"
        return render(request, "home.html", {"message": message})


##get the data in json
def resGet(request):

    try:
        user = User.objects.all().values(
            "id", "fullname", "gender", "email", "status"
        )
        return JsonResponse(list(user), safe=False)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


# post the data in json
def resPost(request):

    if request.method == "POST":

        try:
            data = request.loads(request.body)
            fullname = data.get("fullname")
            email = data.get("email")
            gender = data.get("gender")
            status = data.get("status")

            

            if not all([fullname, email, status, gender]):
                return JsonResponse({"error": "all field must be validate"}, status=400)
            return JsonResponse({
                "fullname":fullname,
                "email":email,
                "status":status,
                "gender":gender,
            }, status=200)
        except Exception as e:
            return JsonResponse({"errors": str(e)}, status=500)
    return JsonResponse({"message": "Only POST allowed"}, status=405)





def getpost(request):

    if request.method == "POST":
        try:
            data = request.loads(request.body)
            fullname = data.get("fullname")
            email = data.get("email")
            status = data.get("status")
            gender = data.get("gender")

            if not all([fullname, email, status, gender]):
                return JsonResponse({"error":"all field must validate"}, status=403)
            
            return JsonResponse({
                "fullname":fullname,
                "email":email,
                "status":status,
                "gender":gender                
            }, status=400)
        
        except Exception as e:
            return JsonResponse({"error":str(e)}, status=500)
    return HttpResponse({"message":'Only post allowed'})


