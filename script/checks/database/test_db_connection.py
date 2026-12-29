from enterprise_knowledge.database.connection import engine
from sqlalchemy import text
try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("Database connection successful:")
        print(result.fetchone()[0])
except Exception as e:
    print("Database connection failed:")
    print(e)
finally:
    engine.dispose()