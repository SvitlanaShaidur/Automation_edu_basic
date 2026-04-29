import requests

def test_delete_user(api_session, base_url):
     response = requests.delete(f"{base_url}/users/2", headers = api_session)

     assert response.status_code == 204
     assert response.text == ""


