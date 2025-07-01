import json

# Load your JSON content
with open('wiki-content.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

# Create a markdown file for each category in the JSON
for category, items in data.items():
    filename = f"{category}.md"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(f"# {category}\n\n")
        for item in items:
            desc = item.get('desc', '')
            code = item.get('code', '')
            f.write(f"## {desc}\n\n")
            f.write(f"```\n{code}\n```\n\n")
        print(f"✅ Created: {filename}")
