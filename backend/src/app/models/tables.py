import user, creator, songs 
from base import Base, engine
Base.metadata.create_all(engine)
print("All tables created successfully.")