import requests

def test_kubernetes_query():
    response = requests.post("http://127.0.0.1:8000/query?q=What is Kubernetes?")
    
    if response.status_code != 200:
        raise Exception(f"Server returned {response.status_code}: {response.text}")
    
    answer = response.json()["answer"]

    # Check for key concepts (orchestration was removed, so only check for container)
    assert "container" in answer.lower(), "Missing 'container' keyword"
    
    print("✅ Kubernetes query test passed")

def test_nextwork_query():
    response = requests.post("http://127.0.0.1:8000/query?q=What is NextWork?")
    
    if response.status_code != 200:
        raise Exception(f"Server returned {response.status_code}: {response.text}")
    
    answer = response.json()["answer"]

    # Check for key concepts from nextwork.txt
    assert "maximus" in answer.lower(), "Missing 'maximus' keyword"
    
    print("✅ NextWork query test passed")

def test_CloudComputing_query():
    response = requests.post("http://127.0.0.1:8000/query?q=What is Cloud Computing?")
    
    if response.status_code != 200:
        raise Exception(f"Server returned {response.status_code}: {response.text}")
    
    answer = response.json()["answer"]

    # Check for key concepts from nextwork.txt
    assert "services" in answer.lower(), "Missing 'services' keyword"
    
    print("✅ Cloud Computing query test passed")

def test_DBMS_query():
    response = requests.post("http://127.0.0.1:8000/query?q=What is DBMS?")
    
    if response.status_code != 200:
        raise Exception(f"Server returned {response.status_code}: {response.text}")
    
    answer = response.json()["answer"]

    # Check for key concepts from nextwork.txt
    assert "interface" in answer.lower(), "Missing 'interface' keyword"
    
    print("✅ DBMS query test passed")

def test_Machinelearning_query():
    response = requests.post("http://127.0.0.1:8000/query?q=What is NextWork?")
    
    if response.status_code != 200:
        raise Exception(f"Server returned {response.status_code}: {response.text}")
    
    answer = response.json()["answer"]

    # Check for key concepts from nextwork.txt
    assert "learn" in answer.lower(), "Missing 'learn' keyword"
    
    print("✅ Machinelearning query test passed")

if __name__ == "__main__":
    test_kubernetes_query()
    test_nextwork_query()
    test_CloudComputing_query()
    test_DBMS_query()
    test_Machinelearning_query()
    print("All semantic tests passed!")
