import pytest
from sqlalchemy import create_engine, text
from uuid import uuid4
import os


DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("Не задана переменная окружения DATABASE_URL")

engine = create_engine(DATABASE_URL)


@pytest.fixture
def teacher_ids():
    return []


@pytest.fixture
def db_connection(teacher_ids):
    connection = engine.connect()
    transaction = connection.begin()

    try:
        yield connection

    finally:
        try:
            for teacher_id in teacher_ids:
                connection.execute(
                    text("""
                        DELETE FROM teacher
                        WHERE teacher_id = :teacher_id
                    """),
                    {"teacher_id": teacher_id}
                )

            transaction.commit()

        except Exception:
            transaction.rollback()
            raise

        finally:
            connection.close()


@pytest.fixture
def teacher_data():
    return {
        "teacher_id": -int(uuid4().int % 2000000000) - 1,
        "email": f"teacher_{uuid4().hex}@example.com"
    }


# Тест на добавление преподавателя
def test_add_teacher(db_connection, teacher_data, teacher_ids):
    teacher_ids.append(teacher_data["teacher_id"])
    db_connection.execute(
        text("""
            INSERT INTO teacher (teacher_id, email, group_id)
            VALUES (:teacher_id, :email, NULL)
        """),
        teacher_data
    )


# Тест на изменение преподавателя
def test_update_teacher(db_connection, teacher_data, teacher_ids):
    teacher_ids.append(teacher_data["teacher_id"])
    db_connection.execute(
        text("""
            INSERT INTO teacher (teacher_id, email, group_id)
            VALUES (:teacher_id, :email, NULL)
        """),
        teacher_data
    )

    new_email = f"updated_{uuid4().hex}@example.com"

    db_connection.execute(
        text("""
            UPDATE teacher SET email = :email
            WHERE teacher_id = :teacher_id
        """),
        {
            "teacher_id": teacher_data["teacher_id"],
            "email": new_email
        }
    )

    result = db_connection.execute(
        text("""
            SELECT email FROM teacher
            WHERE teacher_id = :teacher_id
        """),
        {"teacher_id": teacher_data["teacher_id"]}
    ).scalar_one()

    assert result == new_email


# Тест на удаление преподавателя
def test_delete_teacher(db_connection, teacher_data, teacher_ids):
    teacher_ids.append(teacher_data["teacher_id"])
    db_connection.execute(
        text("""
            INSERT INTO teacher (teacher_id, email, group_id)
            VALUES (:teacher_id, :email, NULL)
        """),
        teacher_data
    )

    db_connection.execute(
        text("""
            DELETE FROM teacher
            WHERE teacher_id = :teacher_id
        """),
        {"teacher_id": teacher_data["teacher_id"]}
    )

    result = db_connection.execute(
        text("""
            SELECT COUNT(*) FROM teacher
            WHERE teacher_id = :teacher_id
        """),
        {"teacher_id": teacher_data["teacher_id"]}
    ).scalar_one()

    assert result == 0
