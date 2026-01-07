from django.urls import include, path

app_name = "taskapi"

urlpatterns = [
    # https://stackoverflow.com/a/49115466/17799171
    # https://medium.com/@suhast_40578/url-namespacing-and-views-in-django-e792c9308366
    path('', include('apps.api.router')),
]