from topicgpt_python import *
import yaml

API = "ollama"
MODEL = "qwen3.8:latest"  # Use the advanced model for cleaning

with open("config.yml", "r") as f:
    config = yaml.safe_load(f)

while True:
    correct_topics(
        API,
        MODEL,
        config["correction"]["output"],  # Use already corrected results
        config["correction"]["prompt"],
        config["generation"]["topic_output"],
        config["correction"]["output"],
        verbose=config["verbose"],
        max_tokens=1000,  # Allow more here
    )
    if input("Repeat?") in ["n", "N"]:
        break
