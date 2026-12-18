#!/usr/bin/env python3
"""Download & optimize every image/video referenced by the scraped articles.

Outputs:
  media/<sha1(url)[:12]>.webp   (images, resized; animated GIFs -> animated WebP)
  media/<sha1(url)[:12]>.svg    (vector images kept as-is)
  media/<sha1(url)[:12]>.mp4    (videos re-encoded to h264, <=880px wide)
  data/media_manifest.json      url -> local file mapping
"""
import concurrent.futures as cf
import hashlib
import io
import json
import os
import re
import subprocess
import threading

import requests
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEDIA = os.path.join(ROOT, 'media')
MANIFEST = os.path.join(ROOT, 'data', 'media_manifest.json')
FFMPEG = os.environ.get('FFMPEG', 'ffmpeg')
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
S = requests.Session()
S.headers.update({'User-Agent': UA})
LOCK = threading.Lock()


def key(url):
    return hashlib.sha1(url.encode()).hexdigest()[:12]


def collect_media(docs):
    """docs: raw Sanity article dicts -> ({url: roles}, {url})"""
    images, videos = {}, set()

    def add(u, role):
        if u:
            images.setdefault(u, set()).add(role)

    for a in docs.values():
        for b in a.get('body') or []:
            t = b.get('_type')
            if t == 'image' and b.get('url'):
                add(b['url'], 'inline')
            if t == 'mediaCarousel':
                for it in b.get('items') or []:
                    im = (it.get('media') or {}).get('image') or {}
                    v = (it.get('media') or {}).get('video') or {}
                    add(im.get('url'), 'inline')
                    if v.get('url'):
                        videos.add(v['url'])
            if t == 'artifactEmbed':
                add(((b.get('mobileFallbackImage') or {}).get('url')), 'inline')
            if t in ('video', 'videoEmbed'):
                add(((b.get('thumbnail') or {}).get('url')), 'thumb')
                for u in re.findall(r'https://assets\.claude\.com/[A-Za-z0-9]+\.(?:mp4|mov|webm)',
                                    json.dumps(b)):
                    videos.add(u)
        add((a.get('hero') or {}).get('url'), 'hero')
        add((a.get('cardImage') or {}).get('url'), 'card')
    return images, videos


def fetch_image(url, roles, manifest):
    k = key(url)
    if k in manifest and os.path.exists(os.path.join(MEDIA, manifest[k]['file'])):
        return
    r = S.get(url, timeout=90)
    r.raise_for_status()
    ct = r.headers.get('content-type', '')
    if 'svg' in ct or url.endswith('.svg'):
        fn = k + '.svg'
        open(os.path.join(MEDIA, fn), 'wb').write(r.content)
        manifest[k] = {'url': url, 'file': fn, 'type': 'svg'}
        return
    im = Image.open(io.BytesIO(r.content))
    w, h = im.size
    maxw = 1400 if ('hero' in roles or 'inline' in roles) else 640
    if getattr(im, 'is_animated', False):
        frames, dur = [], []
        n = im.n_frames
        step = max(1, n // 60)
        for i in range(0, n, step):
            im.seek(i)
            f = im.convert('RGB')
            if w > 900:
                f = f.resize((900, int(h * 900 / w)))
            frames.append(f)
            dur.append(im.info.get('duration', 80) * step)
        fn = k + '.webp'
        frames[0].save(os.path.join(MEDIA, fn), 'WEBP', save_all=True,
                       append_images=frames[1:], duration=dur, loop=0, quality=70, method=4)
        manifest[k] = {'url': url, 'file': fn, 'w': min(w, 900), 'h': int(h * min(1, 900 / w))}
    else:
        c = im.convert('RGB') if im.mode not in ('RGB', 'L') else im
        if w > maxw:
            c = c.resize((maxw, int(h * maxw / w)), Image.LANCZOS)
        fn = k + '.webp'
        c.save(os.path.join(MEDIA, fn), 'WEBP', quality=76, method=4)
        manifest[k] = {'url': url, 'file': fn, 'w': min(w, maxw), 'h': int(h * min(1, maxw / w))}


def fetch_video(url, manifest):
    k = key(url)
    fn = k + '.mp4'
    if k in manifest and os.path.exists(os.path.join(MEDIA, fn)):
        return
    tmp = os.path.join('/tmp', 'dl_' + k)
    with S.get(url, timeout=300, stream=True) as r:
        r.raise_for_status()
        with open(tmp, 'wb') as f:
            for chunk in r.iter_content(1 << 20):
                f.write(chunk)
    subprocess.run([FFMPEG, '-y', '-i', tmp,
                    '-vf', "scale='min(880,iw)':-2:flags=lanczos",
                    '-c:v', 'libx264', '-crf', '33', '-preset', 'veryfast',
                    '-an', '-movflags', '+faststart', '-pix_fmt', 'yuv420p',
                    os.path.join(MEDIA, fn), '-loglevel', 'error'], check=True)
    os.remove(tmp)
    manifest[k] = {'url': url, 'file': fn, 'type': 'video'}


def main():
    os.makedirs(MEDIA, exist_ok=True)
    os.makedirs(os.path.dirname(MANIFEST), exist_ok=True)
    raw = json.load(open(os.path.join(ROOT, 'data', 'articles_raw.json'), encoding='utf-8'))
    manifest = json.load(open(MANIFEST)) if os.path.exists(MANIFEST) else {}
    images, videos = collect_media(raw)
    print('images', len(images), 'videos', len(videos))

    def img_job(item):
        url, roles = item
        try:
            fetch_image(url, roles, manifest)
        except Exception as e:
            print('IMG FAIL', url, str(e)[:90])

    def vid_job(url):
        try:
            fetch_video(url, manifest)
        except Exception as e:
            print('VID FAIL', url, str(e)[:90])

    with cf.ThreadPoolExecutor(8) as ex:
        list(ex.map(img_job, list(images.items())))
    with cf.ThreadPoolExecutor(3) as ex:
        list(ex.map(vid_job, sorted(videos)))
    json.dump(manifest, open(MANIFEST, 'w'), ensure_ascii=False)
    print('manifest entries', len(manifest))


if __name__ == '__main__':
    main()
