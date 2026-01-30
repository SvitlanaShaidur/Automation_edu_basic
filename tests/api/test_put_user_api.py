import requests

def test_update_user_put(api_session):
     url = "https://reqres.in/api/users/2"

     payload = {
         "name" : "Svitlana",
         "country" : "Poland"
     }

     response = requests.put(url, headers = api_session, json = payload)

     # Assertions
     assert response.status_code == 200

     data = response.json()
     print("\nRESPONSE JSON:")
     print(data)

     assert data["name"] == payload["name"]
     assert data["country"] == payload["country"]

     assert "updatedAt" in data