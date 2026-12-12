import json
from PIL import Image

im = Image.open('/tmp/lh.jpg').convert('RGB')
w, h = 1200, 630
sw, sh = im.size
im2 = im.resize((w, int(sh * w / sw)), Image.LANCZOS)
canvas = Image.new('RGB', (w, h), (12, 32, 24))
canvas.paste(im2, (0, (h - im2.height) // 2))
canvas.save('/tmp/d6/assets/img/game-hela-mice-magic.jpg', quality=90)
print('cover built', im2.size)

P = '/tmp/d6/data/items.json'
items = json.load(open(P))
it = [x for x in items if x['slug'] == 'game-hela-mice-magic'][0]
it['image']['src_url'] = 'https://cdn.akamai.steamstatic.com/steam/apps/3161310/library_hero.jpg'
it['image']['alt'] = 'صورة اللعبة الأفقية من صفحتها على Steam'
json.dump(items, open(P, 'w'), ensure_ascii=False, indent=1)
print('image src updated')
