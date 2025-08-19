from unittest.mock import MagicMock

import pytest

from dao.genre import Genre, GenreDAO
from service.genre import GenreService


@pytest.fixture
def genre_dao():
    genre_dao = GenreDAO(None)
    d1 = Genre(id=1, name='Комедия')
    d2 = Genre(id=2, name='Семейный')
    d3 = Genre(id=3, name='Фэнтези')

    genre_dao.get_one = MagicMock(return_value=d1)
    genre_dao.get_all = MagicMock(return_value=[d1, d2, d3])
    genre_dao.create = MagicMock(return_value=Genre(id=1))
    genre_dao.delete = MagicMock(return_value=Genre(id=2))
    genre_dao.update = MagicMock(return_value=Genre(id=3))
    return genre_dao


class TestGenreService:

    @pytest.fixture(autouse=True)
    def genre_service(self, genre_dao):
        """Создает объект класса GenreService"""
        self.genre_service = GenreService(dao=genre_dao)

    def test_get_one(self):
        """Тестирует получение одного объекта """
        genre = self.genre_service.get_one(1)
        assert genre is not None
        assert genre.id is not None
        assert genre .id == 1

    def test_get_all(self):
        """Тестирует получение всех объектов"""
        genres = self.genre_service.get_all()
        assert genres is not None
        assert len(genres) == 3

    def test_create(self):
        """Тестирует создание объекта """
        d = {'name': 'Комедия'}
        genre = self.genre_service.create(d)

        assert genre is not None
        assert genre.id is not None
        assert genre.id == 1

    def test_update(self):
        """Тестирует обновление объекта """
        d = {id: 3, 'name': "Фэнтези"}
        genre = self.genre_service.update(d)

        assert genre is not None
        assert genre.id is not None
        assert genre.id == 3

    def test_delete(self, d2=None):
        """Тестирует удаление объекта """
        genre = self.genre_service.delete(d2)
        assert genre is None

