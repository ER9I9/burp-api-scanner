#!/usr/bin/env python3

import requests
import sys
import time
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


CONFIG_FILE = os.path.join(
    BASE_DIR,
    "config",
    "burp.json"
)


LOGIN_FILE = os.path.join(
    BASE_DIR,
    "config",
    "login.json"
)


PROJECT_FILE = os.path.join(
    BASE_DIR,
    "logs",
    "current_project.txt"
)



# ==========================
# Load Config
# ==========================

with open(CONFIG_FILE, "r") as f:

    config = json.load(f)



# ==========================
# Load Login (OPTIONAL)
# ==========================

login = None


if os.path.exists(LOGIN_FILE):

    try:

        with open(LOGIN_FILE, "r") as f:

            content = f.read().strip()


            # Empty file
            if not content:

                print("[+] login.json empty")
                print("[+] Running unauthenticated scan")


            else:

                login = json.loads(content)


                # Empty JSON {}
                if login == {}:

                    login = None

                    print("[+] Empty login configuration ignored")


                else:

                    print("[+] Login configuration loaded")



    except json.JSONDecodeError:


        print("[!] login.json contains invalid JSON")

        print("[!] Ignoring login configuration")

        login = None



else:


    print("[+] No login configuration found")





# ==========================
# Burp Configuration
# ==========================


BURP_API = config["burp"]["api_url"]

TOKEN = config["burp"]["token"]



REPORT_DIR = os.path.join(
    BASE_DIR,
    config["reports"]["directory"]
)



ISSUE_EVENTS = config["scan"]["issue_events"]

WAIT_TIME = config["scan"]["wait_time"]



headers = {


    "Authorization": f"Bearer {TOKEN}",


    "Content-Type": "application/json"


}




# ==========================
# Start Scan
# ==========================

def start_scan(target):


    payload = {


        "urls": [

            target

        ],



        "scope": {


            "include": [

                {

                    "rule": target

                }

            ],


            "exclude": []

        }


    }



    # Add authentication only when available

    if login:


        payload["application_logins"] = [

            login

        ]



    print("[+] Sending payload:")

    print(
        json.dumps(
            payload,
            indent=4
        )
    )



    response = requests.post(


        f"{BURP_API}/scan",


        headers=headers,


        json=payload


    )



    if response.status_code != 201:


        print("[-] Scan failed")

        print(response.text)

        sys.exit(1)




    location = response.headers.get(
        "Location"
    )



    if not location:


        print("[-] No task location returned")

        sys.exit(1)



    task_id = location.split("/")[-1]



    print()

    print("[+] Scan started")

    print("[+] Target:", target)

    print("[+] Task ID:", task_id)



    return task_id






# ==========================
# Monitor Scan
# ==========================

def monitor_scan(task_id):


    print()

    print("[+] Monitoring scan")



    last_status = None



    while True:


        response = requests.get(


            f"{BURP_API}/scan/{task_id}?issue_events={ISSUE_EVENTS}",


            headers=headers


        )



        if response.status_code != 200:


            print(response.text)

            time.sleep(WAIT_TIME)

            continue




        data = response.json()



        status = data.get(
            "scan_status"
        )



        if status != last_status:


            print("[+] Status:", status)


            last_status = status





        if status == "succeeded":


            print()

            print("[+] Scan completed")


            return data





        if status == "failed":


            print("[-] Scan failed")


            print(
                json.dumps(
                    data,
                    indent=4
                )
            )


            sys.exit(1)



        time.sleep(WAIT_TIME)






# ==========================
# Project ID
# ==========================

def get_project_id():



    if os.path.exists(PROJECT_FILE):


        with open(PROJECT_FILE, "r") as f:


            return f.read().strip()



    return "unknown_project"








# ==========================
# Save Report
# ==========================

def save_report(task_id, data):


    project_id = get_project_id()



    os.makedirs(

        REPORT_DIR,

        exist_ok=True

    )




    raw_file = os.path.join(

        REPORT_DIR,

        f"{project_id}_task{task_id}_raw.json"

    )



    with open(raw_file, "w") as f:


        json.dump(

            data,

            f,

            indent=4

        )





    findings = []



    for event in data.get(

        "issue_events",

        []

    ):



        if event.get("type") == "issue_found":


            issue = event.get(

                "issue",

                {}

            )



            findings.append({


                "name": issue.get("name"),


                "severity": issue.get("severity"),


                "confidence": issue.get("confidence"),


                "url":

                    issue.get("origin","")

                    +

                    issue.get("path",""),



                "description":

                    issue.get("description"),



                "remediation":

                    issue.get("remediation_background")


            })





    report = {


        "project": project_id,


        "task_id": task_id,


        "timestamp": int(time.time()),


        "total_issues": len(findings),


        "issues": findings


    }




    filename = os.path.join(

        REPORT_DIR,

        f"{project_id}_task{task_id}.json"

    )



    with open(filename, "w") as f:


        json.dump(

            report,

            f,

            indent=4

        )




    print()

    print("[+] Report saved")

    print("[+] File:", filename)

    print("[+] Issues:", len(findings))







# ==========================
# Main
# ==========================

if __name__ == "__main__":


    if len(sys.argv) != 2:


        print(

            "Usage: python3 scripts/scan.py <target_url>"

        )


        sys.exit(1)




    target = sys.argv[1]



    task_id = start_scan(target)



    result = monitor_scan(task_id)



    save_report(

        task_id,

        result

    )