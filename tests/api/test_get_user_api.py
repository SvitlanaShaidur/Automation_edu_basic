import requests

def test_get_user(api_session):
    url = "https://reqres.in/api/users/2"

    response = requests.get(url, headers=api_session)

    print("\nRESPONSE JSON:")
    print(response.json())

    assert response.status_code == 200
    assert "data" in response.json()
    assert response.json()["data"]["id"] == 2
