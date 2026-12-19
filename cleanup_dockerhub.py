import os
import json
import urllib.request
import urllib.error
from urllib.parse import quote

username = os.environ["DOCKERHUB_USER"]
password = os.environ["DOCKERHUB_PASS"]
repository = os.environ["IMAGE_REPO"]
current_tag = os.environ["IMAGE_TAG"]
keep_count = int(os.getenv("KEEP_TAGS", "5"))

base_url = f"https://hub.docker.com/v2/repositories/{username}/{repository}"

# Authenticate with Docker Hub
login_data = json.dumps({
    "username": username,
    "password": password
}).encode()

login_request = urllib.request.Request(
    "https://hub.docker.com/v2/users/login/",
    data=login_data,
    headers={"Content-Type": "application/json"},
    method="POST"
)

with urllib.request.urlopen(login_request) as response:
    token = json.loads(response.read())["token"]

headers = {"Authorization": f"JWT {token}"}

# Get all repository tags
tags = []
next_url = f"{base_url}/tags?page_size=100"

while next_url:
    request = urllib.request.Request(next_url, headers=headers)

    with urllib.request.urlopen(request) as response:
        data = json.loads(response.read())

    tags.extend(data.get("results", []))
    next_url = data.get("next")

# Sort tags by most recent update
tags.sort(
    key=lambda tag: tag.get("last_updated") or "",
    reverse=True
)

# Retain latest 5, current deployment and latest tag
protected = {current_tag, "latest"}

for tag in tags[:keep_count]:
    protected.add(tag["name"])

# Delete older tags
for tag in tags:
    tag_name = tag["name"]

    if tag_name in protected:
        print(f"Keeping tag: {tag_name}")
        continue

    delete_url = f"{base_url}/tags/{quote(tag_name, safe='')}/"

    delete_request = urllib.request.Request(
        delete_url,
        headers=headers,
        method="DELETE"
    )

    try:
        with urllib.request.urlopen(delete_request):
            print(f"Deleted old tag: {tag_name}")
    except urllib.error.HTTPError as error:
        raise RuntimeError(
            f"Could not delete tag {tag_name}: HTTP {error.code}"
        ) from error

print("Docker Hub cleanup completed.")
