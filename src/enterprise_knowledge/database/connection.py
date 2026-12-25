from sqlalchemy import create_engine
from enterprise_knowledge.models.config import settings


#create the database engine using the DATABASE_URL from settings
engine=create_engine(settings.DATABASE_URL, echo=settings.DEBUG)