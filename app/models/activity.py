import enum
from sqlalchemy import Column, Integer, String, Float, ForeignKey, Enum, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class LevelEnum(str, enum.Enum):
    beginner = "beginner"
    intermediate = "intermediate"
    advanced = "advanced"
    all_levels = "all_levels"

    @property
    def label_pl(self) -> str:
        labels = {
            "beginner": "Początkujący",
            "intermediate": "Średniozaawansowany",
            "advanced": "Zaawansowany",
            "all_levels": "Wszystkie poziomy",
        }
        return labels[self.value]


class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, index=True)
    description = Column(Text, nullable=True)
    instructor = Column(String(150), nullable=True)
    schedule = Column(String(255), nullable=False)   # e.g. "Pon/Śr 18:00–19:30"
    price_min = Column(Float, nullable=False, default=0.0)
    price_max = Column(Float, nullable=False, default=0.0)
    spots_total = Column(Integer, default=20)
    spots_available = Column(Integer, default=20)
    level = Column(Enum(LevelEnum), nullable=False, default=LevelEnum.all_levels)

    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=False)

    category = relationship("Category", back_populates="activities")
    location = relationship("Location", back_populates="activities")

    @property
    def price_display(self) -> str:
        if self.price_min == 0 and self.price_max == 0:
            return "Bezpłatne"
        if self.price_min == self.price_max:
            return f"{self.price_min:.0f} zł"
        return f"{self.price_min:.0f}–{self.price_max:.0f} zł"

    @property
    def level_label(self) -> str:
        return LevelEnum(self.level).label_pl

    @property
    def spots_status(self) -> str:
        if self.spots_available == 0:
            return "Brak miejsc"
        if self.spots_available <= 3:
            return f"Ostatnie {self.spots_available} miejsc!"
        return f"{self.spots_available} wolnych miejsc"

    def __repr__(self):
        return f"<Activity(id={self.id}, name='{self.name}')>"
