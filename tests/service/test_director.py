from unittest.mock import MagicMock

import pytest

from dao.director import Director, DirectorDAO
from service.director import DirectorService


@pytest.fixture
def director_dao():
    director_dao = DirectorDAO(None)
    d1 = Director(id=1, name='Тейлор Шеридан')
    d2 = Director(id=2, name='Квентин Тарантино')
    d3 = Director(id=3, name='Владимир Вайншток')

    director_dao.get_one = MagicMock(return_value=d1)
    director_dao.get_all = MagicMock(return_value=[d1, d2, d3])
    director_dao.create = MagicMock(return_value=Director(id=1))
    director_dao.delete = MagicMock(return_value=Director(id=2))
    director_dao.update = MagicMock(return_value=Director(id=3))
    return director_dao


class TestDirectorService:

    @pytest.fixture(autouse=True)
    def director_service(self, director_dao):
        """Создает объект класса DirectorService"""
        self.director_service = DirectorService(dao=director_dao)

    def test_get_one(self):
        """Тестирует получение одного объекта """
        director = self.director_service.get_one(1)
        assert director is not None
        assert director.id is not None
        assert director.id == 1

    def test_get_all(self):
        """Тестирует получение всех объектов"""
        directors = self.director_service.get_all()
        assert directors is not None
        assert len(directors) > 0

    def test_create(self):
        """Тестирует создание объекта """
        d = {'name': 'Тейлор Шеридан'}
        director = self.director_service.create(d)

        assert director is not None
        assert director.id is not None
        assert director.id == 1

    def test_update(self):
        """Тестирует обновление объекта """
        d = {id: 3, 'name': "Владимир Вайншток"}
        director = self.director_service.update(d)

        assert director is not None
        assert director.id is not None
        assert director.id == 3

    def test_delete(self, d2=None):
        """Тестирует удаление объекта """
        director = self.director_service.delete(d2)
        assert director is None

