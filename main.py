import random
import os
from datetime import datetime

# Stub for AI Idea Generation.
# Once you have an API key, replace this with an actual LLM call.
def generate_idea():
    concepts = ["WebAssembly", "Rust", "WebSockets", "Computer Vision", "Blockchain", "CRDTs"]
    domains = ["Agriculture", "Space Exploration", "Personal Finance", "Fitness", "Music Generation"]
    
    concept = random.choice(concepts)
    domain = random.choice(domains)
    
    # In the future:
    # prompt = f"Give me a highly creative, bizarre coding project idea combining {concept} and {domain}."
    # return gemini_client.generate_content(prompt).text
    
    return f"Build a {concept} application that revolutionizes {domain} by integrating real-time data streams."

def append_idea(idea):
    today_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file_path = "ideas_pool.md"
    
    if not os.path.exists(file_path):
        with open(file_path, "w") as f:
            f.write("# Daily Creative Code Ideas\n\n")
            
    with open(file_path, "a") as f:
        f.write(f"### {today_str}\n")
        f.write(f"{idea}\n\n---\n\n")

if __name__ == "__main__":
    print("Generating a new creative coding idea...")
    new_idea = generate_idea()
    append_idea(new_idea)
    print("Idea saved to ideas_pool.md.")
