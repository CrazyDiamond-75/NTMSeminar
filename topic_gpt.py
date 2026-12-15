from topicgpt_python import *
import yaml

API = "ollama"
MODEL = "qwen3.8:latest"

with open("config.yml", "r") as f:
    config = yaml.safe_load(f)

# Generate lvl1 topics from the sampled dataset.
# Can be more or less understood as training the model, as it infers topic names.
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

# Not needed, as we don't want to refine our generated topics to generate subtopics
# generate_topic_lvl2()

# Topic assignment for test data
assign_topics(
    API,
    MODEL,
    config["data_test"],
    config["assignment"]["prompt"],
    config["assignment"]["output"],
    config["generation"]["topic_output"],
    verbose=config["verbose"],
)

# Try to correct the assigned topics using another pass over everything.
correct_topics(
    API,
    MODEL,
    config["assignment"]["output"],
    config["correction"]["prompt"],
    config["generation"]["topic_output"],
    config["correction"]["output"],
    verbose=config["verbose"],
)
