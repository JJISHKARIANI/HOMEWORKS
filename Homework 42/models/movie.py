from sqlalchemy.orm import Mapped, mapped_column
from core.database import Base
from sqlalchemy import String,  Boolean, false, func

class Movie(Base):
    __tablename__ = 'movies'

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(50), nullable=False)
    director: Mapped[str] = mapped_column(String(50), nullable=False)
    release_year: Mapped[int] = mapped_column(nullable=True)
    duration_minutes : Mapped[int] = mapped_column(nullable=False)
    is_deleted: Mapped[bool] = mapped_column(Boolean, default=false, server_default=false(), nullable=False)





