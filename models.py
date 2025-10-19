from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid


Base = declarative_base()

# Many to Many Relationship
article_tag_association = Table(
    'articletags', Base.metadata,
    Column('article_id', String(36), ForeignKey('articles.id'), primary_key=True),
    Column('tag_id', String(36), ForeignKey('tags.id'), primary_key=True)
)

class User(Base):
    __tablename__ = "users"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    username = Column(String(15), nullable=False, unique=True) 
    email = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    articles = relationship("Article", back_populates="author", cascade="all, delete-orphan" )
    comments = relationship("Comment", back_populates="commenter", cascade="all, delete-orphan")

class Article(Base):
    __tablename__ = "articles"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String(100))
    text = Column(String)
    slug = Column(String(15), unique=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    read_time = Column(Integer)
    author_id = Column(String(36), ForeignKey("users.id"), nullable=False)

    author = relationship("User", back_populates="articles")
    comments = relationship("Comment", back_populates="article", cascade="all, delete-orphan" )

    # Many to Many Relationship
    tags = relationship("Tag", secondary=article_tag_association, back_populates="articles")

class Comment(Base):
    __tablename__ = "comments"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    text = Column(String)
    article_id = Column(String(36), ForeignKey("articles.id"), nullable=False)
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    article = relationship("Article", back_populates="comments")
    commenter = relationship("User", back_populates="comments")

class Tag(Base):
    __tablename__ = "tags"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String)

    # Many to Many Relationship
    articles = relationship("Article", secondary=article_tag_association, back_populates="tags")