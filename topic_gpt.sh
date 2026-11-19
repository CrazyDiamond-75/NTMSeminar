#!/usr/bin/env sh


# Start the local ollama instance to be used by TopicGPT
ollama serve > ollama.log 2>&1 &
PID=$!

# Terminate the ollama instance, when this script exits
cleanup() {
    kill "$PID" 2>/dev/null
    wait "$PID" 2>/dev/null
}
trap cleanup EXIT INT TERM

# Set (fake) environment variables for TopicGPT
#export OPENAI_API_KEY="ollama"

# Start TopicGPT
# Needs python 3.12 as >=3.13 is not supported by dependencies
source ./.venv/bin/activate
python ./topic_gpt.py

exit
