from fastapi import APIRouter, HTTPException
from app.database.database import execute_query
from app.models.schemas import PatientHistory, VisitDetail

router = APIRouter()

@router.get("/patients/{patient_id}/history", response_model=PatientHistory)
def get_patient_history(patient_id: str):
    patient_query = """
    SELECT * FROM emr_patients
    WHERE patient_id = %s
    """
    patient = execute_query(patient_query, (patient_id,))
    if patient_id is None:
        raise HTTPException(status_code=500, detail="Database error")
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    visits_query = """
    SELECT * FROM emr_visits
    WHERE patient_id = %s
    """
    visits = execute_query(visits_query, (patient_id,))
    if visits is None:
        raise HTTPException(status_code=500, detail="Database error")
    
    visit_details = []
    for visit in visits:
        prescriptions_query = """
        SELECT * FROM emr_prescriptions
        WHERE visit_id = %s
        """
        prescriptions = execute_query(prescriptions_query, (visit["visit_id"],))

        tests_query = """
        SELECT * FROM emr_tests
        WHERE visit_id = %s
        """
        tests = execute_query(tests_query, (visit["visit_id"],))

        visit_detail = VisitDetail(
            **visit,
            prescriptions= prescriptions or [],
            tests = tests or []
        )
        visit_details.append(visit_detail)

    patient_history = PatientHistory(
        **patient[0],
        visits=visit_details
    )
    return patient_history