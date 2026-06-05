from locust import HttpUser, task, between

class InterviewUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def submit_answer(self):
        self.client.post(
            "/submit-answer/",
            json={
                "candidate_id": 1,
                "question_id": 1,
                "answer": "Load testing answer",
                "score": 10
            }
        )

    @task
    def get_answers(self):
        self.client.get("/answers/")

    @task
    def health_check(self):
        self.client.get("/health/db")