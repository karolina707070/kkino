from django.shortcuts import render, get_object_or_404
from django.db.models import Avg, Count
from .models import Movie


def index(request):

    movies = Movie.objects.prefetch_related('genres', 'reviews').annotate(
        avg_rating=Avg('reviews__rating'),
        review_count=Count('reviews')
    )
    return render(request, 'index.html', {'movies': movies})

def movie(request, movie_id=None):
    if movie_id:

        movie = get_object_or_404(Movie.objects.prefetch_related('genres', 'reviews'), id=movie_id)
        return render(request, 'movie_detail.html', {'movie': movie})
    else:

        movies = Movie.objects.all().prefetch_related('genres')
        return render(request, 'movie.html', {'movies': movies})

def reviewer(request):
    return render(request, 'reviewer.html')