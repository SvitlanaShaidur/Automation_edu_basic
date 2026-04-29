import requests

def test_create_user_post(api_session, base_url):
     payload = {
         "name" : "Svitlana",
         "city" : "Warsaw"
     }

     response = requests.post(f"{base_url}/users", headers=api_session, json=payload)

     assert response.status_code == 201

     data = response.json()

     assert data["name"] == payload["name"]
     assert data["city"] == payload["city"]
     assert "id" in data
     assert "createdAt" in data