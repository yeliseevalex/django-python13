import datetime

from django.shortcuts import render
from django.http import (
    HttpResponse, HttpResponseRedirect,
    HttpResponsePermanentRedirect, HttpResponseNotFound,
    HttpResponseBadRequest, HttpResponseForbidden,
    JsonResponse
)
from django.core.serializers.json import DjangoJSONEncoder



def set(request):
    username = request.GET.get("username", "Undefined")
    response = HttpResponse(f"Hello, {username}")

    response.set_cookie("username", username, max_age=10)

    return response

def get(request):
    username = request.COOKIES.get("username")
    return HttpResponse(f"Hello {username}!!!")




# Serialize User
class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class UserEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, User):
            return {"name": obj.name, "age": obj.age}

        return super().default(obj)

# User
def index(request, id):
    people = ["Tom", "Bob", "Alice"]
    if id in range(0, len(people)):
        return HttpResponse(f"Info people {id}, Name: {people[id]}")

    else:
        return HttpResponseNotFound("Not Found")

def access(request, age):
    if age not in range(1, 111):
        return HttpResponseBadRequest("Invalid age")

    if age >= 18:
        return HttpResponse("Access")

    else:
        return HttpResponseForbidden(f"Forbidden age < 18 ({age})")

def user_info(request):
    bob = User("Bob", 20)
    return JsonResponse(bob, safe=False, encoder=UserEncoder)


# Products
def products(request):
    return HttpResponse("Products list")

def info(request, id):
    return HttpResponse(f"Product info {id}")

def details(request):
    category = request.GET.get("category")
    id = request.GET.get("id")
    return HttpResponse(f"Product details Category: {category}, id: {id}")

def new(request):
    return HttpResponse("New products")

def top(request):
    return HttpResponse("Top products")


# def index(request):
#     host = request.META["HTTP_HOST"]
#     user_agent = request.META["HTTP_USER_AGENT"]
#     path = request.path
#     scheme = request.META["HTTP_ACCEPT_ENCODING"]
#     body = request.body
#     content_type = request.META["CONTENT_TYPE"]
#     cookies = request.COOKIES
#
#     if host == "127.0.0.1:8000":
#         return HttpResponse(f"""
#                 <p> host: {host} </p>
#                 <p> user_agent: {user_agent} </p>
#                 <p> path: {path} </p>
#                 <p> scheme: {scheme} </p>
#                 <p> body: {body} </p>
#                 <p> content_type: {content_type} </p>
#                 <p> cookies: {cookies} </p>
#             """, headers={"SecretToken": "12345"}, status=401, reason="Incorrect token")
#     return HttpResponse("<h1>Block</h1>")
#
# def about(request, name, age):
#     return HttpResponse(f"""
#                 <h1>About</h1>
#                 <p> Name: {name} </p>
#                 <p> Age: {age} </p>
#             """)
#
# def contact(request):
#     return HttpResponse("<p>Contact</p>")
#
# def something(request):
#     return HttpResponse("<h1>Something</h1>")
# def index_new(request):
#     return HttpResponsePermanentRedirect("/products")