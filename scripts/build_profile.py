#!/usr/bin/env python3

import json
import os


# ==========================
# Paths
# ==========================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


PROFILE_DIR = os.path.join(
    BASE_DIR,
    "config",
    "full_config"
)


OUTPUT = os.path.join(
    PROFILE_DIR,
    "profile.json"
)


# ==========================
# Configuration Files
# ==========================

files = [

    # Scanner configuration
    "audit.json",

    # Crawler configuration
    "crawl.json",

    # Target scope
    "scope.json",

    # Browser cookies / cookie jar
    "cookie_jar.json",

    # Recorded login macros
    "macros.json",

    # Session validation and automatic macro execution
    "session_handling_rules.json"

]


# ==========================
# Deep Merge Function
# ==========================

def deep_merge(source, destination):

    for key, value in source.items():

        if (
            key in destination
            and isinstance(destination[key], dict)
            and isinstance(value, dict)
        ):

            deep_merge(
                value,
                destination[key]
            )

        else:

            destination[key] = value



# ==========================
# Build Profile
# ==========================

profile = {}


for file in files:

    path = os.path.join(
        PROFILE_DIR,
        file
    )


    if not os.path.exists(path):

        print(f"[-] Missing {file}")
        continue



    print(f"[+] Loading {file}")


    try:

        with open(path, "r") as f:

            data = json.load(f)


    except json.JSONDecodeError:

        print(f"[-] Invalid JSON in {file}")
        continue



    deep_merge(
        data,
        profile
    )



# ==========================
# Save Profile
# ==========================

with open(
    OUTPUT,
    "w"
) as f:

    json.dump(
        profile,
        f,
        indent=4
    )



print()
print("[+] Created profile.json")
print("[+] Output:", OUTPUT)