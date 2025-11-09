from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://postgres:olaf05@localhost:5432/taskmanager"

#engine - cria a conexão com o banco de dados
engine = create_engine(DATABASE_URL)
#SessionLocal - cria uma sessão para interagir com o banco de dados
#autocommit - é para definir se as transações serão confirmadas automaticamente
#autoflush - é para definir se as mudanças serão enviadas automaticamente ao banco de dados
#bind - é para associar a sessão ao engine criado
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
#Base - classe base para os modelos do banco de dados
Base = declarative_base()

