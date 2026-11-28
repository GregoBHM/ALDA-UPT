def evaluate(api, student, lab_id, code):
    with api(student) as client:
        return client.post("/api/student/run-tests", json={
            "laboratory_id": str(lab_id), "language": "cpp", "code": code,
        })
