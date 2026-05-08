from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    host = request.META["HTTP_HOST"]
    user_agent = request.META["HTTP_USER_AGENT"]
    path = request.path
    scheme = request.META["HTTP_ACCEPT_ENCODING"]
    body = request.body
    content_type = request.META["CONTENT_TYPE"]
    cookies = request.COOKIES

    if host == "127.0.0.1:8000":
        return HttpResponse(f"""
                <p> host: {host} </p>
                <p> user_agent: {user_agent} </p>
                <p> path: {path} </p>
                <p> scheme: {scheme} </p>
                <p> body: {body} </p>
                <p> content_type: {content_type} </p>
                <p> cookies: {cookies} </p>
            """, headers={"SecretToken": "12345"}, status=401, reason="Incorrect token")
    return HttpResponse("<h1>Block</h1>")

def about(request, name, age):
    return HttpResponse(f"""
                <h1>About</h1>
                <p> Name: {name} </p>
                <p> Age: {age} </p>
            """)

def contact(request):
    return HttpResponse("<p>Contact</p>")

def something(request):
    return HttpResponse("<h1>Something</h1>")