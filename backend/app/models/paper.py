# backend/app/models.py
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, UUID, Table, func
#from sqlalchemy.dialects.sqlite import UUID as SQLiteUUID
import uuid
from sqlalchemy import Uuid
#
from sqlalchemy.orm import relationship, backref
from sqlalchemy.orm import declarative_base
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.ext.associationproxy import association_proxy

Base = declarative_base()

# Association tables
author_paper_association = Table(
    'author_paper_association',
    Base.metadata,
    Column('author_id', Uuid(as_uuid=True), ForeignKey('author.id'), primary_key=True),
    Column('paper_id', Uuid(as_uuid=True), ForeignKey('paper.id'), primary_key=True),
    Column('author_position', Integer, primary_key=True)
)

keyword_paper_association = Table(
    'keyword_paper_association',
    Base.metadata,
    Column('keyword_id', Uuid(as_uuid=True), ForeignKey('keyword.id'), primary_key=True),
    Column('paper_id', Uuid(as_uuid=True), ForeignKey('paper.id'), primary_key=True)
)

# Models
class Paper(Base):
    __tablename__ = 'paper'
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    publication_year = Column(Integer)
    journal = Column(String)
    conference = Column(String)
    doi = Column(String)
    url = Column(String)
    abstract = Column(Text)
    bibtex = Column(Text)
    notes = Column(Text)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    #authors = relationship('Author', secondary=author_paper_association, backref=backref('papers', secondary=author_paper_association, back_populates='papers'))
    authors = relationship(
        'Author',
        secondary=author_paper_association,
        back_populates='papers'
    )
    #keywords = relationship('Keyword', secondary=keyword_paper_association, backref=backref('papers', secondary=keyword_paper_association, back_populates='papers'))
    keywords = relationship(
        'Keyword',
        secondary=keyword_paper_association,
        back_populates='papers'
    )
    summaries = relationship('Summary', backref='paper')
    attachments = relationship('Attachment', backref='paper')

    @hybrid_property
    def author_order(self):
        return [author.name for author in self.authors]

class Author(Base):
    __tablename__ = 'author'
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    papers = relationship(
        'Paper',
        secondary=author_paper_association,
        back_populates='authors'
    )

class Keyword(Base):
    __tablename__ = 'keyword'
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False, unique=True)
    papers = relationship(
        'Paper',
        secondary=keyword_paper_association,
        back_populates='keywords'
    )

class Summary(Base):
    __tablename__ = 'summary'
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    paper_id = Column(Uuid(as_uuid=True), ForeignKey('paper.id'), nullable=False)
    language = Column(String, nullable=False)
    summary_type = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    content_format = Column(String, nullable=False)

class Attachment(Base):
    __tablename__ = 'attachment'
    id = Column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    paper_id = Column(Uuid(as_uuid=True), ForeignKey('paper.id'), nullable=False)
    original_filename = Column(String, nullable=False)
    stored_filename = Column(String, nullable=False)
    relative_path = Column(String, nullable=False)
    mime_type = Column(String, nullable=False)
    created_at = Column(DateTime, default=func.now())
