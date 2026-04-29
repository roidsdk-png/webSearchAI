from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Enum as SQLEnum, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from enum import Enum
from core.database import Base


class TaskStatus(str, Enum):
    PENDING = "pending"
    CRAWLING = "crawling"
    ANALYZING = "analyzing"
    COMPLETED = "completed"
    FAILED = "failed"


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    website_url = Column(String, nullable=False)
    topic = Column(String, nullable=False)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    user_language = Column(String, default="en")  # Language requested by user
    status = Column(SQLEnum(TaskStatus), default=TaskStatus.PENDING)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    error_message = Column(String, nullable=True)

    # Relationships
    analyzed_pages = relationship("AnalyzedPage", back_populates="task", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Task(id={self.id}, url={self.website_url}, status={self.status})>"


class AnalyzedPage(Base):
    __tablename__ = "analyzed_pages"

    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(Integer, ForeignKey("tasks.id", ondelete="CASCADE"), nullable=False)
    page_url = Column(String, nullable=False)
    publish_date = Column(DateTime, nullable=True)
    is_relevant = Column(Boolean, default=False)
    ai_summary = Column(String, nullable=True)
    keywords = Column(JSON, default=list)  # Array of keywords
    sentiment_score = Column(Integer, nullable=True)  # -100 to 100
    content_language = Column(String, nullable=True)  # Detected language of the page
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    task = relationship("Task", back_populates="analyzed_pages")

    def __repr__(self):
        return f"<AnalyzedPage(id={self.id}, url={self.page_url}, relevant={self.is_relevant})>"
