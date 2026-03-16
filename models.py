from typing import Optional

from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import String,ForeignKey

from database import Base


class Janr(Base):
    __tablename__ = "janrs"

    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(150))

    films:Mapped[list["Film"]]=relationship("Film",back_populates="janr")


class Film(Base):
    __tablename__ = "films"

    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(150))

    image:Mapped[Optional[str]]=mapped_column(nullable=True)
    video:Mapped[Optional[str]]=mapped_column(nullable=True)

    janr_id:Mapped[int]=mapped_column(ForeignKey('janrs.id'))
    janr: Mapped["Janr"] = relationship("Janr", back_populates="films")