
with open('js/gameEngine.js', 'r', encoding='utf-8') as f:
    content = f.read()

import re

# Fix corrupted log lines
content = re.sub(r'log\(\?  \?\?了\?注\?記\?\(\?\?: \), \'special\'\);', 'log(\?? \ 收回了專注標記！(剩餘: \)\, \'special\');', content)
content = re.sub(r'log\(\? CPU  \?\?了\?注\?記\?\(\?\?: \), \'special\'\);', 'log(\?? CPU \ 收回了專注標記！(剩餘: \)\, \'special\');', content)

with open('js/gameEngine.js', 'w', encoding='utf-8') as f:
    f.write(content)
print('Fixed syntax error')

