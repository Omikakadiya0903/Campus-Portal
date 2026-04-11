from locust import HttpUser, task, between

class CampusPortalUser(HttpUser):
    # This simulates a user waiting between 1 to 3 seconds before their next click
    wait_time = between(1, 3)

    def on_start(self):
        # 1. Fetch the login page so Django gives us a fresh CSRF cookie
        response = self.client.get("/accounts/login/")
        
        # We must extract the CSRF token from the cookie to pass the security check
        csrf_token = response.cookies.get("csrftoken")
        
        if csrf_token:
            # 2. Automatically log the swarms of users in as 'student1'
            self.client.post("/accounts/login/", data={
                "username": "student1",
                "password": "testpass123",
                "csrfmiddlewaretoken": csrf_token,
                "next": "/accounts/dashboard/"
            }, headers={"Referer": f"{self.client.base_url}/accounts/login/"})

    @task(4)
    def view_dashboard(self):
        # High frequency task: User checks their main accounts dashboard
        self.client.get("/accounts/dashboard/")

    @task(3)
    def view_attendance(self):
        # Medium frequency task: User reviews their attendance/risk
        self.client.get("/attendance/risk/")

    @task(2)
    def view_partner_finder(self):
        # User looks for project partners
        self.client.get("/partnerfi/")

    @task(1)
    def view_guestrooms(self):
        # Low frequency task: User checks guest room availability
        self.client.get("/guestroom/")
