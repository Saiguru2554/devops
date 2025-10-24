import requests

def test_docker_container():
    try:
        response = requests.get("http://localhost:8080", timeout=5)
        assert response.status_code == 200
        print("✅ Docker container is running and returned status 200")
        # Optional: check if PHP content is served
        # assert "expected string" in response.text
    except Exception as e:
        print(f"❌ Test failed: {e}")
        exit(1)

if __name__ == "__main__":
    test_docker_container()

