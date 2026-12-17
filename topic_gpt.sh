#!/usr/bin/env sh
#
# Description of the script.
# Requires a local ollama or hipfire installation.

# Start the local ollama instance to be used by TopicGPT
#ollama serve > ollama.log 2>&1 &

# Use hipfire instead, but start it on the same port like Ollama's fake OpenAI endpoint:
hipfire serve 11434 > hipfire.log 2>&1 &

PID=$!

# Terminate the ollama/hipfire instance, when this script exits
cleanup() {
    kill "$PID" 2>/dev/null
    wait "$PID" 2>/dev/null
}
trap cleanup EXIT INT TERM

# Start TopicGPT
# Needs python 3.12 as >=3.13 is not supported by dependencies
source ./.venv/bin/activate
python ./topic_gpt.py

exit
