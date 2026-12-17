# backend/tests/test_models.py
import pytest
from backend.app.database import get_session
from backend.app.models import Paper, Author, Keyword, Summary, Attachment

def test_paper_creation():
    session = get_session()
    paper = Paper(title="Test Paper", publication_year=2023)
    session.add(paper)
    session.commit()
    assert paper.id is not None

def test_author_creation():
    session = get_session()
    author = Author(name="John Doe")
    session.add(author)
    session.commit()
    assert author.id is not None

def test_keyword_creation():
    session = get_session()
    keyword = Keyword(name="Test Keyword")
    session.add(keyword)
    session.commit()
    assert keyword.id is not None

def test_summary_creation():
    session = get_session()
    paper = Paper(title="Test Paper", publication_year=2023)
    summary = Summary(paper=paper, language="en", summary_type="brief", content="Test summary", content_format="text")
    session.add(summary)
    session.commit()
    assert summary.id is not None

def test_attachment_creation():
    session = get_session()
    paper = Paper(title="Test Paper", publication_year=2023)
    attachment = Attachment(paper=paper, original_filename="test.pdf", stored_filename="test.pdf", relative_path="attachments/test.pdf", mime_type="application/pdf")
    session.add(attachment)
    session.commit()
    assert attachment.id is not None
