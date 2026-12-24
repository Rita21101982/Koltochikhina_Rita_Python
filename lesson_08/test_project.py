from projects_api import YougileProjectsApi
from dotenv import load_dotenv
import os
import pytest

load_dotenv()

my_token = os.getenv('TOKEN')

api = YougileProjectsApi("https://ru.yougile.com/", my_token)


def test_create_project():
    title = "Проект"
    result = api.create_project(title)
    assert result.status_code == 201
    assert result.json()["id"] is not None


def test_update_project():
    title = "Проект"
    result = api.create_project(title)
    new_id = result.json()["id"]
    new_title = "Новый проект"
    result = api.update_project(new_title, new_id)
    assert result.status_code == 200


def test_get_project_id():
    title = "Проект"
    result = api.create_project(title)
    new_id = result.json()["id"]
    found_project = api.get_project_id(new_id)
    assert found_project.status_code == 200


def test_create_project_no_title():
    title = ""
    result = api.create_project(title)
    assert result.status_code == 400


def test_update_project_not_ex():
    new_title = "Новый проект"
    result = api.update_project(new_title, "123")
    assert result.status_code == 404


@pytest.mark.xfail
def test_get_project_no_id():
    found_project = api.get_project_id("")
    assert found_project.status_code == 400
