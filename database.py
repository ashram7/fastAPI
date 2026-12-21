from sqlalchemy import create_engine, MetaData
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# DB 주소 (환경변수가 없으면 SQLite)
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./myapi.db")

# SQLAlchemy 1.4는 postgres://로 시작하는 주소를 인식하지 못한다.
# postgres:// 로 시작하는 주소를 SQLAlchemy가 인식하는 postgresql:// 로 변환
if SQLALCHEMY_DATABASE_URL.startswith("postgres://"):
    SQLALCHEMY_DATABASE_URL = SQLALCHEMY_DATABASE_URL.replace("postgres://", "postgresql://", 1)

# engine 생성 (SQLite 일 때만 check_same_thread 사용)
if SQLALCHEMY_DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL,
        connect_args={"check_same_thread": False}
    )
else:
    engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
naming_convention = {
    "ix": 'ix_%(column_0_label)s',
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(column_0_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s"
}
Base.metadata = MetaData(naming_convention=naming_convention)
# "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s"
# answer 테이블의 question_id가 question 테이블을 참조한다면 다음 이름이 생성
# "fk": "fk_answer_question_id_question"

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
