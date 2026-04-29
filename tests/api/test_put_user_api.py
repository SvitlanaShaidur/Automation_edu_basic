import requests

def test_update_user_put(api_session, base_url):
     payload = {
         "name" : "Svitlana",
         "country" : "Poland"
     }

     response = requests.put(f"{base_url}/users/2", headers = api_session, json = payload)

     assert response.status_code == 200

     data = response.json()

     assert data["name"] == payload["name"]
     assert data["country"] == payload["country"]
     assert "updatedAt" in data