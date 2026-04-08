import os
dir_path = os.path.dirname(os.path.abspath(__file__))
proxy_file = os.path.join(dir_path, 'proxies.txt')
with open(proxy_file, 'r', encoding='utf-8') as f:
    lines = f.readlines()
fixed = []
count = 0
for line in lines:
    line = line.strip()
    if not line:
        continue
    if not line.startswith('http://') and not line.startswith('https://'):
        line = 'http://' + line
        count += 1
    fixed.append(line)
with open(proxy_file, 'w', encoding='utf-8') as f:
    f.write(chr(10).join(fixed) + chr(10))
print(f'Done! {count} proxies added http:// prefix, total {len(fixed)} proxies.')
