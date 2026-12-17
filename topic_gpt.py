from topicgpt_python import *
import yaml

API = "ollama"
# Too slow sadly, would take 12 hours for the test set using ollama.
# MODEL = "qwen3.8:latest"
# Lightweight model, takes around 2-3 hours for the test set using hipfire. Hallucinates a bit.
# MODEL = "qwen3.5:0.8b-mq6"
# Middle ground, takes around 6-7 hours for the test set using hipfire. Runs on maximal load.
MODEL = "qwen3.5:9b"

with open("config.yml", "r") as f:
    config = yaml.safe_load(f)

# Generate lvl1 topics from the sampled dataset.
# Can be more or less understood as training the model, as it infers topic names.
# This is useless for the task we want to do, as we don't want to discover new topics or topic representations, but rather assign already known topics to the dataset.
# In other words: Training the model can't be done, as the model is already trained to identify known topics in a text.
"""
generate_topic_lvl1(
    API,
    MODEL,
    config["data_train"],
    config["generation"]["prompt"],
    config["generation"]["seed"],
    config["generation"]["output"],
    config["generation"]["topic_output"],
    verbose=config["verbose"],
)
"""

# Not needed, as we don't want to refine topics to generate subtopics
# generate_topic_lvl2()

# Topic assignment for test data
"""
assign_topics(
    API,
    MODEL,
    config["data_test"],  # Use validation set for now...
    config["assignment"]["prompt"],
    config["assignment"]["output"],
    config["generation"]["topic_output"],
    verbose=config["verbose"],
    max_tokens=500,  # Helps stopping endless loops when they occur.
)
"""

# Try to correct the assigned topics using another pass over everything.
# Very fast in comparison to previous calls so we can do this as well.
correct_topics(
    API,
    MODEL,
    config["assignment"]["output"],
    config["correction"]["prompt"],
    config["generation"]["topic_output"],
    config["correction"]["output"],
    verbose=["verbose"],
    max_tokens=500,  # ...
)
