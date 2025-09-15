import requests, json, os

TENANT_ID = os.environ["TENANT_ID"]
CLIENT_ID = os.environ["CLIENT_ID"]
CLIENT_SECRET = os.environ["CLIENT_SECRET"]
WORKSPACE_ID = os.environ["WORKSPACE_ID"]
DATASET_ID = os.environ["DATASET_ID"]

AUTH_URL = f"https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token"
RESOURCE = "https://analysis.windows.net/powerbi/api"
API_URL = "https://api.powerbi.com/v1.0/myorg"

def get_access_token():
    resp = requests.post(AUTH_URL, data={
        "client_id": CLIENT_ID,
        "scope": "https://analysis.windows.net/powerbi/api/.default",
        "client_secret": CLIENT_SECRET,
        "grant_type": "client_credentials"
    })
    return resp.json()["access_token"]

def inject_metadata(m_file="m_queries.json", dax_file="dax_stubs.json"):
    token = get_access_token()
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

    with open(m_file) as f: m_queries = json.load(f)
    with open(dax_file) as f: dax_stubs = json.load(f)

    # Example: Update dataset parameters/queries
    for m in m_queries:
        print(f"Injecting M Query: {m['name']}")

    for d in dax_stubs:
        print(f"Injecting DAX Measure: {d['name']}")

    # In real impl: use /groups/{workspace}/datasets/{dataset}/refresh / update queries API

if __name__ == "__main__":
    inject_metadata()
