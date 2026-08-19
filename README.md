# Burp API Scanner

Automated Burp Suite Professional scanning project using the Burp REST API.

The project can:
- Start Burp Suite Professional
- Create or load Burp projects
- Load custom scan configurations
- Start automated scans
- Retrieve scan results
- Save reports
- Be integrated into Jenkins later

--------------------------------------------------
PROJECT STRUCTURE
--------------------------------------------------

burp-api-scanner/
├── burp/
│   ├── start_burp.sh
│   └── README.md
│
├── config/
│   ├── burp.json
│   ├── login.json
│   └── full_config/
│       ├── audit.json
│       ├── cookie_jar.json
│       ├── crawl.json
│       ├── macros.json
│       ├── profile.json
│       ├── scope.json
│       └── session_handling_rules.json
│
├── projects/
│   └── *.burp
│
├── reports/
│   └── *.json
│
├── logs/
│   └── current_project.txt
│
└── scripts/
    ├── build_profile.py
    ├── load_profile.py
    ├── load_project.py
    └── scan.py


--------------------------------------------------
REQUIREMENTS
--------------------------------------------------

The project requires:

- Burp Suite Professional
- Java
- Python 3
- curl
- Burp REST API on port 1337
- An authorized target application

Check the environment:

    java -version
    python3 --version
    curl --version


--------------------------------------------------
HOW THE PROJECT WORKS
--------------------------------------------------

The normal workflow is:

    Start Burp
        |
        v
    Create/load project
        |
        v
    Burp API :1337
        |
        v
    Start scan
        |
        v
    Burp crawls and audits target
        |
        v
    Retrieve results
        |
        v
    Save JSON report


--------------------------------------------------
1. START BURP WITH A NEW PROJECT
--------------------------------------------------

Go to the project:

    cd /opt/burp-api-scanner

Start a new project:

    bash burp/start_burp.sh new

A new project will be created inside:

    projects/

Example:

    projects/automation_1786351320.burp


--------------------------------------------------
2. START BURP WITH AN EXISTING PROJECT
--------------------------------------------------

Example:

    bash burp/start_burp.sh projects/test.burp

Or:

    bash burp/start_burp.sh /opt/burp-api-scanner/projects/test.burp


--------------------------------------------------
3. VERIFY THE BURP API
--------------------------------------------------

After Burp starts:

    curl http://127.0.0.1:1337/v0.1/openapi.json

If Burp is working correctly, the API returns the Burp API
OpenAPI definition.

You can also check port 1337:

    sudo ss -lptn 'sport = :1337'


--------------------------------------------------
MODE 1 - NORMAL SCAN
--------------------------------------------------

This uses the current/default Burp configuration.

    cd /opt/burp-api-scanner

    bash burp/start_burp.sh new

    python3 scripts/scan.py http://127.0.0.1:3000


Using an existing project:

    bash burp/start_burp.sh projects/test.burp

    python3 scripts/scan.py http://127.0.0.1:3000


--------------------------------------------------
MODE 2 - CUSTOM SCAN CONFIGURATION
--------------------------------------------------

Build the configuration profile:

    python3 scripts/build_profile.py

Start Burp:

    bash burp/start_burp.sh new

Load the profile:

    python3 scripts/load_profile.py

Start the scan:

    python3 scripts/scan.py http://127.0.0.1:3000


The process is:

    config files
         |
         v
    build_profile.py
         |
         v
    profile.json
         |
         v
    Burp API
         |
         v
    load_profile.py
         |
         v
    Burp configuration
         |
         v
    scan.py
         |
         v
    Target


--------------------------------------------------
TARGETS
--------------------------------------------------

The target is provided directly to scan.py.

Example:

    python3 scripts/scan.py http://127.0.0.1:3000

Another example:

    python3 scripts/scan.py http://127.0.0.1:5000

Only scan applications and systems that you are authorized to test.


--------------------------------------------------
SCAN REPORTS
--------------------------------------------------

Reports are saved inside:

    reports/

Example:

    reports/automation_1785936712_task3.json

Raw results may also be saved:

    reports/automation_1785936712_task3_raw.json


--------------------------------------------------
LOGS
--------------------------------------------------

Current project:

    logs/current_project.txt

Burp log:

    /var/log/burp.log

Burp PID:

    /var/run/burp.pid


--------------------------------------------------
STOPPING BURP
--------------------------------------------------

Check the Burp process:

    sudo ss -lptn 'sport = :1337'

Stop the process using its PID:

    sudo kill PID


--------------------------------------------------
RECOMMENDED NORMAL WORKFLOW
--------------------------------------------------

    cd /opt/burp-api-scanner

    bash burp/start_burp.sh new

    curl http://127.0.0.1:1337/v0.1/openapi.json

    python3 scripts/scan.py http://127.0.0.1:3000


--------------------------------------------------
RECOMMENDED CUSTOM CONFIG WORKFLOW
--------------------------------------------------

    cd /opt/burp-api-scanner

    python3 scripts/build_profile.py

    bash burp/start_burp.sh new

    python3 scripts/load_profile.py

    python3 scripts/scan.py http://127.0.0.1:3000


--------------------------------------------------
JENKINS FUTURE WORKFLOW
--------------------------------------------------

The project is designed to later run through Jenkins.

The planned pipeline is:

    Jenkins
       |
       v
    Start Burp
       |
       v
    Wait for API :1337
       |
       v
    Load configuration
       |
       v
    Start scan
       |
       v
    Monitor scan
       |
       v
    Save report
       |
       v
    Publish results


--------------------------------------------------
QUICK REFERENCE
--------------------------------------------------

Start new project:

    bash burp/start_burp.sh new

Start existing project:

    bash burp/start_burp.sh projects/test.burp

Check API:

    curl http://127.0.0.1:1337/v0.1/openapi.json

Build profile:

    python3 scripts/build_profile.py

Load profile:

    python3 scripts/load_profile.py

Start scan:

    python3 scripts/scan.py http://127.0.0.1:3000

Check Burp:

    sudo ss -lptn 'sport = :1337'

Check current project:

    cat logs/current_project.txt


--------------------------------------------------
IMPORTANT
--------------------------------------------------

Always verify the target and Burp scope before running an automated
scan.

Do not store passwords, API keys, session tokens, or other sensitive
credentials inside configuration files or source control.

Use this project only against systems you are authorized to test.
