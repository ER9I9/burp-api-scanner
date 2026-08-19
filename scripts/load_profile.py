#!/usr/bin/env python3

import requests
import json
import os
import sys


# ==========================
# Paths
# ==========================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


PROFILE_FILE = os.path.join(
    BASE_DIR,
    "config",
    "full_config",
    "profile.json"
)


# ==========================
# Burp API
# ==========================

BURP_API = "http://127.0.0.1:1337/v0.1"

TOKEN = "PBUpZmVsPYy6JUdWmJ90phzxUylCilSR"


headers = {

    "Authorization": f"Bearer {TOKEN}",

    "Content-Type": "application/json"

}



# ==========================
# Load Profile
# ==========================

def load_profile():

    print("[+] Loading profile")


    if not os.path.exists(PROFILE_FILE):

        print("[-] Profile not found:")
        print(PROFILE_FILE)

        sys.exit(1)



    try:

        with open(PROFILE_FILE, "r") as f:

            profile = json.load(f)


    except json.JSONDecodeError as e:

        print("[-] Invalid JSON in profile.json")

        print(e)

        sys.exit(1)



    print("[+] Profile loaded")


    return profile





# ==========================
# Send Configuration
# ==========================

def send_configuration(config):


    print("[+] Sending configuration to Burp")



    payload = {


        "configurations": [


            {


                "type": "CustomConfiguration",


                "config": json.dumps(config)


            }


        ]

    }



    payload_size = len(
        json.dumps(payload)
    )


    print("[+] Payload size:")

    print(
        payload_size,
        "bytes"
    )



    response = requests.put(


        f"{BURP_API}/configuration",


        headers=headers,


        json=payload


    )



    print()

    print(
        "[+] HTTP Status:",
        response.status_code
    )



    if response.text:

        print(response.text)



    # Burp returns 202 when it accepts and processes the configuration

    if response.status_code not in [200, 201, 202]:


        print()

        print("[-] Configuration rejected by Burp")

        sys.exit(1)



    print()

    print("[+] Configuration accepted by Burp")





# ==========================
# Main
# ==========================

if __name__ == "__main__":


    profile = load_profile()



    print()

    print("[+] Profile root keys:")



    for key in profile.keys():

        print(
            "   -",
            key
        )



    print()



    send_configuration(profile)