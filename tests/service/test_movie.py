from unittest.mock import MagicMock

import pytest

from dao.movie import Movie, MovieDAO
from service.movie import MovieService


@pytest.fixture
def movie_dao():
    movie_dao = MovieDAO(None)
    d1 = Movie(id=1, title="Первый", description="Об истории", trailer="www.youtube.com/watch&",
               year=2025, rating=1, genre_id=2, director_id=3)
    d2 = Movie(id=2, title="Второй", description="О ненастном вторнике", trailer="www.youtube.com/watch&",
               year=2024, rating=4, genre_id=5, director_id=6)
    d3 = Movie(id=3, title="Третий", description="О милом псе", trailer="www.youtube.com/watch&",
               year=2023, rating=7, genre_id=8, director_id=9)

    movie_dao.get_one = MagicMock(return_value=d1)
    movie_dao.get_all = MagicMock(return_value=[d1, d2, d3])
    movie_dao.create = MagicMock(return_value=Movie(id=1))
    movie_dao.delete = MagicMock(return_value=Movie(id=2))
    movie_dao.update = MagicMock(return_value=Movie(id=3))
    return movie_dao


class TestMovieService:

    @pytest.fixture(autouse=True)
    def movie_service(self, movie_dao):
        """Создает объект класса MovieService"""
        self.movie_service = MovieService(dao=movie_dao)

    def test_get_one(self):
        """Тестирует получение одного объекта """
        movie = self.movie_service.get_one(1)
        assert movie is not None
        assert movie.id is not None
        assert movie.id == 1

    def test_get_all(self):
        """Тестирует получение всех объектов"""
        movies = self.movie_service.get_all()
        assert movies is not None
        assert len(movies) > 0
        #for movie in movies:
            #assert isinstance(movie, Movie)

    def test_create(self):
        """Тестирует создание объекта """
        d = {'name': 'Первый'}
        movie = self.movie_service.create(d)

        assert movie is not None
        assert movie.id is not None
        assert movie.id == 1

    def test_update(self):
        """Тестирует обновление объекта """
        d = {id: 3, 'name': "Третий"}
        movie = self.movie_service.update(d)

        assert movie is not None
        assert movie.id is not None
        assert movie.id == 3

    def test_delete(self, d2=None):
        """Тестирует удаление объекта """
        movie = self.movie_service.delete(d2)
        assert movie is None
