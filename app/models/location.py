from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.core.database import Base


class Location(Base):
    __tablename__ = "locations"

    id = Column(Integer, primary_key=True, index=True)
    city = Column(String(100), nullable=False)
    district = Column(String(100), nullable=True)
    address = Column(String(255), nullable=False)

    activities = relationship("Activity", back_populates="location")

    @property
    def full_address(self) -> str:
        parts = [self.address, self.district, self.city]
        return ", ".join(p for p in parts if p)

    def __repr__(self):
        return f"<Location(id={self.id}, city='{self.city}', address='{self.address}')>"
