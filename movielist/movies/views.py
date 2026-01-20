from django.shortcuts import render
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import ListView, DetailView
from django.urls import reverse_lazy

from .models import Movie


def home(request):
    return render(request, "home.html")


class MovieList(ListView):
    model = Movie
    template_name = "movies/index.html"
    context_object_name = "movies"


class MovieDetail(DetailView):
    model = Movie
    template_name = "movies/detail.html"
    context_object_name = "movie"


class MovieCreate(CreateView):
    model = Movie
    fields = ["title", "year", "genre", "watched"]


class MovieUpdate(UpdateView):
    model = Movie
    fields = ["title", "year", "genre", "watched"]


class MovieDelete(DeleteView):
    model = Movie
    success_url = reverse_lazy("movies_index")


