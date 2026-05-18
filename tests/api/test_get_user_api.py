import requests


def test_get_user(api_session, base_url):
    response = requests.get(f"{base_url}/users/2", headers=api_session)

    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert data["data"]["id"] == 2
