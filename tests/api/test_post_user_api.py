import requests

def test_create_user_post(api_session):
     url = "https://reqres.in/api/users"

     payload = {
         "name" : "Svitlana",
         "city" : "Warsaw"
     }

     response = requests.post(url, headers = api_session, json = payload)

     # Assertions
     assert response.status_code == 201

     data = response.json()
     print("\nRESPONSE JSON:")
     print(data)

     assert data["name"] == payload["name"]
     assert data["city"] == payload["city"]

     assert "id" in data
     assert "createdAt" in data