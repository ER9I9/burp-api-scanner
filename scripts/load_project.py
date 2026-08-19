#!/usr/bin/env python3

import os
import sys
import shutil
import subprocess


# ==========================
# Paths
# ==========================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


PROJECT_DIR = os.path.join(
    BASE_DIR,
    "projects"
)


BURP_PROJECT = os.path.join(
    BASE_DIR,
    "automation.burp"
)


# ==========================
# Load Existing Project
# ==========================

def load_project(project_name):


    # Add .burp extension automatically
    if not project_name.endswith(".burp"):

        project_name += ".burp"



    source = os.path.join(
        PROJECT_DIR,
        project_name
    )


    if not os.path.exists(source):

        print("[-] Project not found")
        print(source)

        sys.exit(1)



    print("[+] Project found:")
    print(source)



    # Backup current project if exists

    if os.path.exists(BURP_PROJECT):

        backup = BURP_PROJECT + ".backup"

        shutil.copy(
            BURP_PROJECT,
            backup
        )

        print("[+] Current project backed up:")
        print(backup)



    # Replace automation project

    shutil.copy(
        source,
        BURP_PROJECT
    )


    print("[+] Project loaded successfully")
    print("[+] Active project:")
    print(BURP_PROJECT)





# ==========================
# Main
# ==========================

if __name__ == "__main__":


    if len(sys.argv) != 2:

        print(
            "Usage: python3 scripts/load_project.py <project_name>"
        )

        print(
            "Example: python3 scripts/load_project.py automation_1785933941"
        )

        sys.exit(1)



    load_project(
        sys.argv[1]
    )