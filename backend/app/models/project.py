from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Text, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.database import Base
import uuid

class Project(Base):
    __tablename__ = "projects"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), nullable=False) # Simplified for now
    title = Column(String, default="Untitled Project")
    description = Column(Text)
    source_type = Column(String, nullable=False) # 'upload', 'from_scratch'
    status = Column(String, default="draft") # 'draft', 'processing', 'complete', 'failed'
    style = Column(String, default="cinematic")
    prompt_text = Column(Text)
    source_file_url = Column(Text)
    metadata = Column(JSON, default={})
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
