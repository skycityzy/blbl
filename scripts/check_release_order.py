"""Refuse to publish an older version or change the installed signing identity."""
import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def main():
    candidate = json.loads(Path("dist/release-metadata.json").read_text(encoding="utf-8"))
    repository = os.environ.get("GH_REPO")
    if repository != "skycityzy/blbl":
        raise ValueError("Release publishing is restricted to skycityzy/blbl")
    request = Request(
        "https://api.github.com/repos/" + repository + "/releases/latest",
        headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json"},
    )
    try:
        with urlopen(request, timeout=30) as response:
            release = json.load(response)
    except HTTPError as error:
        if error.code == 404:
            print("First stable application release")
            return
        raise
    assets = [a for a in release["assets"] if a["name"] == "release-metadata.json"]
    if len(assets) != 1:
        raise ValueError("Latest release does not contain exactly one release metadata asset")
    url = assets[0]["browser_download_url"]
    prefix = "https://github.com/skycityzy/blbl/releases/download/"
    if not url.startswith(prefix):
        raise ValueError("Unexpected release metadata origin")
    with urlopen(url, timeout=30) as response:
        previous = json.load(response)
    if int(candidate["versionCode"]) <= int(previous["versionCode"]):
        raise ValueError("versionCode must increase beyond the latest published release")
    for key in ("applicationId", "certificateSha256"):
        if candidate[key] != previous[key]:
            raise ValueError("Release identity changed: " + key)
    print("Release version and signing identity are consistent")


if __name__ == "__main__":
    main()
