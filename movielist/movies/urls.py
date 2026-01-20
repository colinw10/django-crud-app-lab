from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    path("movies/", views.MovieList.as_view(), name="movies_index"),
    path("movies/<int:pk>/", views.MovieDetail.as_view(), name="movies_detail"),
    path("movies/create/", views.MovieCreate.as_view(), name="movies_create"),
    path("movies/<int:pk>/update/", views.MovieUpdate.as_view(), name="movies_update"),
    path("movies/<int:pk>/delete/", views.MovieDelete.as_view(), name="movies_delete"),
]

