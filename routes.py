from fastapi import APIRouter, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from database import is_reconnectable_error, run_with_db_retry
from models import Candidate, Question, Answer, Result, Summary

router = APIRouter()


# ---------------- SAFE DB OPERATION ---------------- #

def safe_db_operation(operation):

    try:
        return run_with_db_retry(operation)

    except Exception as error:

        if is_reconnectable_error(error):
            raise HTTPException(
                status_code=503,
                detail="Database connection failed after retries. Please try again."
            )

        if isinstance(error, SQLAlchemyError):
            raise HTTPException(
                status_code=500,
                detail=f"Database operation failed: {str(error)}"
            )

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# ---------------- DATABASE HEALTH CHECK ---------------- #

@router.get("/health/db")
def database_health():

    def operation(db):
        db.execute(text("SELECT 1"))
        return {"database": "connected"}

    return safe_db_operation(operation)


# ---------------- ADD CANDIDATE ---------------- #

@router.post("/add-candidate/")
def add_candidate(data: dict):

    def operation(db):

        new_candidate = Candidate(
            name=data["name"],
            email=data["email"],
            skills=data["skills"]
        )

        db.add(new_candidate)
        db.commit()
        db.refresh(new_candidate)

        return {
            "message": "Candidate added successfully",
            "candidate_id": new_candidate.id
        }

    return safe_db_operation(operation)


# ---------------- ADD QUESTION ---------------- #

@router.post("/add-question/")
def add_question(data: dict):

    def operation(db):

        new_question = Question(
            question=data["question"],
            difficulty=data["difficulty"],
            role=data["role"]
        )

        db.add(new_question)
        db.commit()
        db.refresh(new_question)

        return {
            "message": "Question added successfully",
            "question_id": new_question.id
        }

    return safe_db_operation(operation)


# ---------------- SUBMIT ANSWER ---------------- #

@router.post("/submit-answer/")
def submit_answer(data: dict):

    def operation(db):

        # Check candidate exists
        candidate = db.query(Candidate).filter(
            Candidate.id == data["candidate_id"]
        ).first()

        if not candidate:
            raise Exception("Candidate ID not found")

        # Check question exists
        question = db.query(Question).filter(
            Question.id == data["question_id"]
        ).first()

        if not question:
            raise Exception("Question ID not found")

        new_answer = Answer(
            candidate_id=data["candidate_id"],
            question_id=data["question_id"],
            answer=data["answer"],
            score=data.get("score", 0)
        )

        db.add(new_answer)
        db.commit()
        db.refresh(new_answer)

        return {
            "message": "Answer stored successfully",
            "answer_id": new_answer.id
        }

    return safe_db_operation(operation)


# ---------------- GET ANSWERS ---------------- #

@router.get("/answers/")
def get_answers():

    def operation(db):

        answers = db.query(Answer).all()

        return answers

    return safe_db_operation(operation)


# ---------------- STORE RESULT ---------------- #

@router.post("/store-result/")
def store_result(data: dict):

    def operation(db):

        candidate = db.query(Candidate).filter(
            Candidate.id == data["candidate_id"]
        ).first()

        if not candidate:
            raise Exception("Candidate ID not found")

        result = Result(
            candidate_id=data["candidate_id"],
            total_score=data["total_score"],
            feedback=data["feedback"]
        )

        db.add(result)
        db.commit()
        db.refresh(result)

        return {
            "message": "Result stored successfully",
            "result_id": result.id
        }

    return safe_db_operation(operation)


# ---------------- STORE SUMMARY ---------------- #

@router.post("/store-summary/")
def store_summary(data: dict):

    def operation(db):

        candidate = db.query(Candidate).filter(
            Candidate.id == data["candidate_id"]
        ).first()

        if not candidate:
            raise Exception("Candidate ID not found")

        summary = Summary(
            candidate_id=data["candidate_id"],
            summary=data["summary"],
            recommendation=data["recommendation"]
        )

        db.add(summary)
        db.commit()
        db.refresh(summary)

        return {
            "message": "Summary stored successfully",
            "summary_id": summary.id
        }

    return safe_db_operation(operation)
#imports

#home API
@router.get("/")
def home():
    return {"message": "AI Interview Backend Running Successfully"}
    ...

#health API
@router.get("/health/db")
def database_health():
    ...

#submit answer API        
@router.post("/submit-answer/")
def submit_answer(data: dict):
    ...

# get answers API

@router.get("/answers/")
def get_answers():
    ...

# store-result API

@router.post("/store-result/")
def store_result(data: dict):
    ...

# store-summary API

@router.post("/store-summary/")
def store_summary(data: dict):
    ...

# ADD BELOW THIS

@router.get("/results/")
def get_results():

    def operation(db):
        return db.query(Result).all()

    return safe_db_operation(operation)


@router.get("/summaries/")
def get_summaries():

    def operation(db):
        return db.query(Summary).all()

    return safe_db_operation(operation)# submit-answer API

@router.post("/submit-answer/")
def submit_answer(data: dict):
    ...

# get answers API

@router.get("/answers/")
def get_answers():
    ...

# store-result API

@router.post("/store-result/")
def store_result(data: dict):
    ...

# store-summary API

@router.post("/store-summary/")
def store_summary(data: dict):
    ...

# ADD BELOW THIS

@router.get("/results/")
def get_results():

    def operation(db):
        return db.query(Result).all()

    return safe_db_operation(operation)


@router.get("/summaries/")
def get_summaries():

    def operation(db):
        return db.query(Summary).all()

    return safe_db_operation(operation)