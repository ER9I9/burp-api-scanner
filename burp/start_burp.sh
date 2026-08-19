#!/bin/bash


echo "[+] Starting Burp Suite Professional"


BASE_DIR="/root/burp-api-scanner"

PROJECT_DIR="$BASE_DIR/projects"
LOG_DIR="$BASE_DIR/logs"


mkdir -p "$PROJECT_DIR"
mkdir -p "$LOG_DIR"



# ==========================
# Project selection
# ==========================


if [ "$1" == "new" ] || [ -z "$1" ]; then


    PROJECT_ID="automation_$(date +%s)"

    PROJECT="$PROJECT_DIR/${PROJECT_ID}.burp"


    echo "[+] Creating new project"

    echo "$PROJECT_ID" > "$LOG_DIR/current_project.txt"



else


    PROJECT_PATH="$1"


    if [ ! -f "$PROJECT_PATH" ]; then

        echo "[-] Project not found:"
        echo "$PROJECT_PATH"

        exit 1

    fi



    PROJECT=$(realpath "$PROJECT_PATH")


    PROJECT_ID=$(basename "$PROJECT" .burp)


    echo "[+] Loading existing project"

    echo "$PROJECT_ID" > "$LOG_DIR/current_project.txt"


fi



echo "[+] Project ID:"
echo "$PROJECT_ID"


echo "[+] Project file:"
echo "$PROJECT"



# ==========================
# Start Burp
# ==========================


java \
--add-opens=java.desktop/javax.swing=ALL-UNNAMED \
--add-opens=java.base/java.lang=ALL-UNNAMED \
--add-opens=java.base/jdk.internal.org.objectweb.asm=ALL-UNNAMED \
--add-opens=java.base/jdk.internal.org.objectweb.asm.tree=ALL-UNNAMED \
--add-opens=java.base/jdk.internal.org.objectweb.asm.Opcodes=ALL-UNNAMED \
-javaagent:/root/Burpsuite-Professional/loader.jar \
-noverify \
-jar /root/Burpsuite-Professional/burpsuite_pro_v2026.jar \
--project-file="$PROJECT" \
--unpause-spider-and-scanner &



BURP_PID=$!


echo "[+] Burp PID:"
echo "$BURP_PID"



echo "[+] Waiting for Burp API..."



until curl -s http://127.0.0.1:1337/v0.1/openapi.json > /dev/null

do

    sleep 2

done



echo "[+] Burp API ready"
