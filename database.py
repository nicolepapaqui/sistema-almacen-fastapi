from sqlmodel import create_engine, Session, SQLModel

postgres_url = "postgresql://postgres:nZXT1244@localhost:5432/store"

engine = create_engine(postgres_url, echo=True) 

def get_session():
    with Session(engine) as session:
        yield session