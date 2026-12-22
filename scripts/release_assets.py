"""Validate a signed APK and assemble the immutable GitHub Release asset set."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess


def properties(path):
    return dict(
        line.strip().split("=", 1)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apk", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path("dist"))
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    version = properties(root / "version.properties")
    identity = properties(root / "config/release.properties")
    tag = "v" + version["versionName"]
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
        raise ValueError("Invalid release version")
    if os.environ.get("GITHUB_REF_TYPE") == "tag" and os.environ.get("GITHUB_REF_NAME") != tag:
        raise ValueError("The tag does not match version.properties")
    if int(version["versionCode"]) < 33:
        raise ValueError("Self-maintained release versionCode must be at least 33")

    sdk = Path(os.environ.get("ANDROID_HOME") or os.environ["ANDROID_SDK_ROOT"])
    build_tools = sdk / "build-tools" / "34.0.0"
    badging = subprocess.run(
        [str(build_tools / "aapt"), "dump", "badging", str(args.apk)],
        check=True, capture_output=True, text=True,
    ).stdout
    package = re.search(r"package: name='([^']+)' versionCode='([^']+)' versionName='([^']+)'", badging)
    if not package or package.groups() != (
        identity["applicationId"], version["versionCode"], version["versionName"],
    ):
        raise ValueError("Built APK package/version does not match release configuration")
    signature = subprocess.run(
        [str(build_tools / "apksigner"), "verify", "--verbose", "--print-certs", str(args.apk)],
        check=True, capture_output=True, text=True,
    ).stdout
    signer = re.search(r"Signer #1 certificate SHA-256 digest: ([0-9a-fA-F]+)", signature)
    if not signer or signer.group(1).lower() != identity["certificateSha256"]:
        raise ValueError("APK was not signed with the persistent release certificate")
    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    latest = re.search(r"^##\s+([0-9.]+)\s*$", changelog, re.M)
    if not latest or latest.group(1) != version["versionName"]:
        raise ValueError("CHANGELOG first version does not match version.properties")

    args.out.mkdir(parents=True, exist_ok=True)
    named = args.out / ("blbl-" + version["versionName"] + "-release.apk")
    latest_apk = args.out / "blbl-latest-release.apk"
    shutil.copy2(args.apk, named)
    shutil.copy2(args.apk, latest_apk)
    (args.out / "CHANGELOG.md").write_text(changelog, encoding="utf-8")
    digest = hashlib.sha256(args.apk.read_bytes()).hexdigest()
    (args.out / "SHA256SUMS").write_text(
        digest + "  " + named.name + "\n" + digest + "  " + latest_apk.name + "\n",
        encoding="utf-8",
    )
    metadata = {
        "applicationId": identity["applicationId"],
        "versionName": version["versionName"],
        "versionCode": int(version["versionCode"]),
        "certificateSha256": identity["certificateSha256"],
        "sha256": digest,
        "downloadUrl": "https://github.com/skycityzy/blbl/releases/download/" + tag + "/" + named.name,
        "sourceCommit": os.environ.get("GITHUB_SHA"),
    }
    (args.out / "release-metadata.json").write_text(
        json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(metadata))
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as stream:
            stream.write("tag=" + tag + "\nversion=" + version["versionName"] + "\n")


if __name__ == "__main__":
    main()
