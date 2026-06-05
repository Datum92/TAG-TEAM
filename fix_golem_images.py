import re

with open('js/gameData.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix GOLEM image mapping
golem_mapping = {
    'GOL-01': 'The Golem_01.png',
    'GOL-02': 'The Golem_02.png',
    'GOL-03': 'The Golem_3.png',
    'GOL-04': 'The Golem_04.png',
    'GOL-05': 'The Golem_04.png',
    'GOL-06': 'The Golem_05.png',
    'GOL-07': 'The Golem_05.png',
    'GOL-08': 'The Golem_05.png',
    'GOL-09': 'The Golem_06.png',
    'GOL-10': 'The Golem_06.png',
}

# The previous script already replaced paths like `imagePath: 'assets/The Golem_02.png'` for GOL-03, etc.
# We need to search for the card definitions and replace their imagePath explicitly.
for card_id, correct_img in golem_mapping.items():
    # Find the line for the card
    pattern = r"'" + card_id + r"': \{ id: '" + card_id + r"',.*?imagePath: '(.*?)',"
    def replacer(match):
        return match.group(0).replace(match.group(1), f"assets/{correct_img}")
    content = re.sub(pattern, replacer, content)

with open('js/gameData.js', 'w', encoding='utf-8') as f:
    f.write(content)

print("Golem image paths fixed")
