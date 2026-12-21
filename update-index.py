import os, datetime
from urllib.parse import quote

os.chdir(os.path.dirname(os.path.abspath(__file__)))

EXTS = ('.html', '.md')
SKIP = {'index.html', 'README.md'}

files = []
for name in os.listdir('.'):
    if name.endswith(EXTS) and name not in SKIP:
        st = os.stat(name)
        files.append((st.st_mtime, name, st.st_size))

files.sort(reverse=True)  # 最新的檔案排前面

rows = []
for mtime, name, size in files:
    date = datetime.datetime.fromtimestamp(mtime).strftime('%Y/%m/%d')
    rows.append(
        f'<tr>'
        f'<td><a href="{quote(name)}">{name}</a></td>'
        f'<td align="right">{size // 1024} KB</td>'
        f'<td>{date}</td>'
        f'</tr>'
    )

today = datetime.date.today().strftime('%Y/%m/%d')

html = (
    '<!DOCTYPE html>\n'
    '<html lang="zh-Hant">\n'
    '<head><meta charset="UTF-8"><title>僅供娛樂</title></head>\n'
    '<body>\n'
    '<h1>目錄</h1>\n'
    '<table border="1" cellpadding="4" cellspacing="0">\n'
    '<tr><th align="left">檔案</th><th align="right">大小</th>'
    '<th align="left">更新日期</th></tr>\n'
    + '\n'.join(rows) + '\n'
    '</table>\n'
    f'<p>最後更新：{today}</p>'
    '</body>\n'
    '</html>\n'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f'已更新 index.html（{len(files)} 個檔案）')