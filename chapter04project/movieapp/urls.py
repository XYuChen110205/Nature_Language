
from django.contrib import admin
from django.urls import path
from . import views
app_name="movie"
urlpatterns = [
    # path("index",views.index),
    # path("default",views.defult)
    path("add",views.add),
    path("all",views.all),
    path("query",views.query),
    path("update",views.update),
    path("delete",views.delete),
    path("addmovie",views.addmovie,name="addmovie"),
    path("listmovie",views.listmovie,name="listmovie"),
    path("removiemovie/<int:id>",views.removiemovie,name="removiemovie"),
]
