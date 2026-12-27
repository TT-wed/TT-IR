from pathlib import Path
from PIL import Image

folder = Path(__file__).resolve().parent
atlas_file = folder / "图标抠图母版.png"
names = ["葡萄", "芒果", "樱桃", "香蕉", "苹果", "蓝莓", "李子",
         "菠萝", "梨", "橙子", "杏", "猕猴桃", "桃子", "油桃",
         "哈密瓜", "木瓜", "红心西柚", "西瓜", "黑莓", "草莓", "树莓"]
src = Image.open(atlas_file).convert("RGBA")
assert src.width % 7 == 0 and src.height % 3 == 0, "Atlas grid must be 7x3"
cw, ch = src.width // 7, src.height // 3
for i, name in enumerate(names):
    tile = src.crop(((i%7)*cw, (i//7)*ch, (i%7+1)*cw, (i//7+1)*ch))
    tile = tile.resize((512,512), Image.Resampling.LANCZOS)
    rgba = Image.new("RGBA", (512,512), (220,35,38,0))
    rgba.putalpha(tile.getchannel("A"))
    rgba.save(folder/(name+".png"), format="PNG", optimize=True)
assert sum((folder/(n+".png")).exists() for n in names) == 21
print("Produced 21 transparent PNGs at 512x512 pixels.")
