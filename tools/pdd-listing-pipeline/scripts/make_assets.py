"""把原图 + 详情图 PNG 打包成拼多多上架素材。

用法：
    python make_assets.py <原图> <输出目录> [--detail-dir 详情图] [--crop l,t,r,b]

产出：
    <输出目录>/主图_800x800.jpg      1:1，无文字无水印，≤3MB
    <输出目录>/详情图/*.jpg          宽 750px、高 ≤1500px、单张 ≤1MB
"""
import argparse
import os
import shutil
from PIL import Image

MAX_DETAIL_BYTES = 1 * 1024 * 1024


def make_main(src, out_dir, crop=None):
    im = Image.open(src).convert('RGB')
    w, h = im.size
    if crop:
        l, t, r, b = [int(v) for v in crop.split(',')]
        im = im.crop((l, t, r, b))
    else:
        side = min(w, h)
        left = (w - side) // 2
        top = (h - side) // 2
        im = im.crop((left, top, left + side, top + side))
    im = im.resize((800, 800), Image.LANCZOS)
    out = os.path.join(out_dir, '主图_800x800.jpg')
    im.save(out, 'JPEG', quality=95)
    print('main ->', out, os.path.getsize(out) // 1024, 'KB')
    return out


def make_detail(src, out_path):
    im = Image.open(src).convert('RGB')
    w, h = im.size
    scale = 750.0 / w
    if h * scale > 1500:
        scale = 1500.0 / h
    im = im.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
    for q in (88, 84, 80, 76, 72, 68, 64, 60):
        im.save(out_path, 'JPEG', quality=q, optimize=True)
        if os.path.getsize(out_path) <= MAX_DETAIL_BYTES:
            break
    print('detail ->', os.path.basename(out_path), im.size, os.path.getsize(out_path) // 1024, 'KB')
    return out_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('out_dir')
    ap.add_argument('--detail-dir', default='详情图')
    ap.add_argument('--crop', default=None, help='主图裁切 l,t,r,b（原图像素）；省略则中心正方形裁切')
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    make_main(args.src, args.out_dir, args.crop)

    d_out = os.path.join(args.out_dir, '详情图')
    os.makedirs(d_out, exist_ok=True)
    if os.path.isdir(args.detail_dir):
        files = sorted(f for f in os.listdir(args.detail_dir)
                       if f.lower().endswith(('.png', '.jpg', '.jpeg')))
        for f in files:
            stem = os.path.splitext(f)[0]
            make_detail(os.path.join(args.detail_dir, f), os.path.join(d_out, stem + '.jpg'))
    else:
        print('skip details: not a dir ->', args.detail_dir)


if __name__ == '__main__':
    main()
