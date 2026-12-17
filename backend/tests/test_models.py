# backend/tests/test_models.py

import pytest

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.app.models import (
    Base,
    Paper,
    Author,
    Keyword,
    Summary,
    Attachment,
)


@pytest.fixture
def session():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    @event.listens_for(test_engine, "connect")
    def enable_foreign_keys(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(bind=test_engine)

    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        expire_on_commit=False,
    )

    with TestingSessionLocal() as db:
        yield db

    test_engine.dispose()


def test_paper_creation(session):
    paper = Paper(
        title="Test Paper",
        publication_year=2023,
    )

    session.add(paper)
    session.commit()

    assert paper.id is not None


def test_author_creation(session):
    author = Author(name="John Doe")

    session.add(author)
    session.commit()

    assert author.id is not None


def test_keyword_creation(session):
    keyword = Keyword(name="Test Keyword")

    session.add(keyword)
    session.commit()

    assert keyword.id is not None


def test_summary_creation(session):
    paper = Paper(
        title="Test Paper",
        publication_year=2023,
    )

    summary = Summary(
        paper=paper,
        language="en",
        summary_type="brief",
        content="Test summary",
        content_format="text",
    )

    session.add(paper)
    session.add(summary)
    session.commit()

    assert summary.id is not None


def test_attachment_creation(session):
    paper = Paper(
        title="Test Paper",
        publication_year=2023,
    )

    attachment = Attachment(
        paper=paper,
        original_filename="test.pdf",
        stored_filename="test.pdf",
        relative_path="attachments/test.pdf",
        mime_type="application/pdf",
    )

    session.add(paper)
    session.add(attachment)
    session.commit()

    assert attachment.id is not None