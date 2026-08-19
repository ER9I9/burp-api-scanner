# Burp API Scanner - Configuration

This folder contains the Burp Suite Professional configuration files used by the automated scanning project.

## Structure

config/
├── burp.json
├── login.json
└── full_config/
    ├── audit.json
    ├── cookie_jar.json
    ├── crawl.json
    ├── macros.json
    ├── profile.json
    ├── scope.json
    └── session_handling_rules.json

## Files

### burp.json
General Burp Suite configuration.
MAKE SURE TO CHANGE YOUR TOKEN

### login.json
Authentication and login configuration used for authenticated scans, keep it empty if you don't want to make the login.

### full_config/

- `audit.json` - Scanner/audit configuration.
- `crawl.json` - Crawling and discovery configuration.
- `scope.json` - Target scope and exclusions.
- `macros.json` - Burp macros used to automate request sequences.
- `cookie_jar.json` - Cookie/session information.
- `session_handling_rules.json` - Rules for maintaining sessions.
- `profile.json` - Combined Burp configuration profile.

