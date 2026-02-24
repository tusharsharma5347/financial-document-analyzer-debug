import os
from datetime import datetime

from celery import Celery

from db import SessionLocal, AnalysisResult
from main import run_crew


CELERY_BROKER_URL = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
CELERY_RESULT_BACKEND = os.getenv(
    "CELERY_RESULT_BACKEND", "redis://localhost:6379/0"
)

celery_app = Celery(
    "financial_document_analyzer",
    broker=CELERY_BROKER_URL,
    backend=CELERY_RESULT_BACKEND,
)


@celery_app.task
def process_analysis_task(analysis_id: int, query: str, file_path: str) -> None:
    """Background task that runs the Crew analysis and stores the result in the DB."""
    db = SessionLocal()
    analysis = None
    try:
        analysis = db.query(AnalysisResult).filter(AnalysisResult.id == analysis_id).first()
        if analysis is None:
            return

        analysis.status = "processing"
        db.commit()

        result = run_crew(query=query, file_path=file_path)

        analysis.status = "completed"
        analysis.analysis_text = str(result)
        analysis.completed_at = datetime.utcnow()
        db.commit()

    except Exception as exc:  # noqa: BLE001
        if analysis is not None:
            analysis.status = "failed"
            analysis.error_message = str(exc)
            db.commit()
    finally:
        db.close()

        # Best-effort cleanup of the PDF file after processing
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except OSError:
                pass

