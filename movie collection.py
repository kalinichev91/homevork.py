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
    # Создаем коллекцию
my_collection = MovieCollection("Мои любимые фильмы")

# Создаем фильмы
film1 = Movie("Начало", "Кристофер Нолан", 2010, "фантастика")
film2 = Movie("Крестный отец", "Фрэнсис Форд Коппола", 1972, "драма")

# Добавляем в коллекцию
my_collection.add_movie(film1)
my_collection.add_movie(film2)

# Оцениваем фильмы
my_collection.rate_movie("Начало", 9)
my_collection.rate_movie("Крестный отец", 10)

# Получаем статистику
stats = my_collection.get_stats()
print(f"Всего фильмов: {stats['total_movies']}")
print(f"Количество оцененных фильмов: {stats['rated_movies']}")
print(f"Средний рейтинг: {stats['average_rating']:.2f}")
print(f"Самый популярный жанр: {stats['most_common_genre']}")
print(f"Количество высоких оценок (≥ 8): {stats['high_rated_count']}")

# Ищем фильмы по жанру
fantasy_movies = my_collection.get_movies_by_genre("фантастика")
print("Фильмы жанра 'фантастика':")
for movie in fantasy_movies:
    print(movie)