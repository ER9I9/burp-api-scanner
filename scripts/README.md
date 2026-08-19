Scripts for automating Burp Suite scans.

- build_profile.py   : Merge config/full_config/*.json into profile.json
- load_profile.py    : Apply profile.json to running Burp (PUT /configuration)
- load_project.py    : Copy a project file to automation.burp
- scan.py            : Start and monitor a scan, save JSON report

Usage: python3 <script> [arguments]
