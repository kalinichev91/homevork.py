class Movie:
    def __init__(self, title, director, year, genre):
        self.title = title
        self.director = director
        self.year = year
        self.genre = genre
        self.rating = None

    def set_rating(self, rating):
        if 1 <= rating <= 10:
            self.rating = rating
        else:
            raise ValueError("Рейтинг должен быть от 1 до 10")

    def is_high_rated(self):
        return self.rating is not None and self.rating >= 8

    def __str__(self):
        rating_str = self.rating if self.rating is not None else 'Нет оценки'
        return f"{self.title} ({self.year}) - {self.director} [{self.genre}] ★{rating_str}"


class MovieCollection:
    def __init__(self, name):
        self.name = name
        self.movies = []

    def add_movie(self, movie):
        self.movies.append(movie)

    def remove_movie(self, title):
        self.movies = [movie for movie in self.movies if movie.title != title]

    def get_movie_by_title(self, title):
        for movie in self.movies:
            if movie.title == title:
                return movie
        return None

    def rate_movie(self, title, rating):
        movie = self.get_movie_by_title(title)
        if movie:
            movie.set_rating(rating)

    def get_top_movies(self, limit=5):
        rated_movies = [movie for movie in self.movies if movie.rating is not None]
        rated_movies.sort(key=lambda x: x.rating, reverse=True)
        return rated_movies[:limit]

    def get_movies_by_genre(self, genre):
        return [movie for movie in self.movies if movie.genre == genre]

    def get_stats(self):
        total_movies = len(self.movies)
        rated_movies = [movie for movie in self.movies if movie.rating is not None]
        rated_count = len(rated_movies)

        average_rating = (sum(movie.rating for movie in rated_movies) / rated_count) if rated_count > 0 else 0
        genre_count = {}
        
        for movie in self.movies:
            genre_count[movie.genre] = genre_count.get(movie.genre, 0) + 1
            
        most_common_genre = max(genre_count, key=genre_count.get) if genre_count else None
        high_rated_count = sum(1 for movie in rated_movies if movie.is_high_rated())

        return {
            'total_movies': total_movies,
            'rated_movies': rated_count,
            'average_rating': average_rating,
            'most_common_genre': most_common_genre,
            'high_rated_count': high_rated_count
        }

    def __str__(self):
        return f"Коллекция '{self.name}' содержит {len(self.movies)} фильмов."