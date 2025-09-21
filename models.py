from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class Tache(Base):
    __tablename__ = "taches"

    id = Column(Integer, primary_key=True, index=True)
    titre = Column(String, nullable=False)
    description = Column(String, nullable=True)
    terminee = Column(Boolean, default=False)

    def __repr__(self):
        return f"<Tache(id={self.id}, titre={self.titre}, terminee={self.terminee})>"
