import requests

def test_delete_user(api_session):
     url = "https://reqres.in/api/users/2"

     response = requests.delete(url, headers = api_session)

     # Assertions
     assert response.status_code == 204

     assert response.text == ""


