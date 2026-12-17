# backend/app/models/__init__.py

from .paper import (
    Base,
    Paper,
    Author,
    Keyword,
    Summary,
    Attachment,
    author_paper_association,
    keyword_paper_association,
)
