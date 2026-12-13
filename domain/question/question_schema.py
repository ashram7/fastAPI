import datetime

from pydantic import BaseModel, field_validator
from domain.answer.answer_schema import Answer
from domain.user.user_schema import User

class Question(BaseModel):
    id: int
    subject: str
    content: str
    create_date: datetime.datetime
    answers: list[Answer] = []
    user: User | None
    modify_date: datetime.datetime | None = None
    voter: list[User] = []

class QuestionCreate(BaseModel):
    subject: str
    content: str
    @field_validator('subject', 'content')
    @classmethod
    # pydantic의 @field_validator가 붙은 메서드는 pydantic이 내부에서 자동으로 클래스 메서드(classmethod) 로 바꿔 줍니다. 그래서 첫 번째 매개변수로 클래스 자신(cls)을 받는 게 맞다. 아니면 @classmethod라고 구체적으로 명기해주면 경고가 사라진다.
    def not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError('빈 값은 허용되지 않습니다.')
        return v

class QuestionList(BaseModel):
    total: int = 0
    # 변수명: 자료형 = 기본값
    question_list: list[Question] = []

class QuestionUpdate(QuestionCreate):
    question_id: int

class QuestionDelete(BaseModel):
    question_id: int

class QuestionVote(BaseModel):
    question_id: int