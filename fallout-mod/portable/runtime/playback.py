"""One audio device per game. No external media processes."""
import ctypes as c
import hashlib
import json
import math
import os
from pathlib import Path
import re

# Keep the virtual Data path when MO2 overlays scripts on a separate audio bank.
ROOT = Path(__file__).absolute().parent


class Audio:
    def __init__(self, root=ROOT):
        self.lib = c.CDLL(str(root / ('audio.dll' if os.name=='nt' else 'audio.so')))
        path_type = c.c_wchar_p if os.name=='nt' else c.c_char_p
        self.lib.duration.argtypes = [path_type]
        self.lib.duration.restype = c.c_double
        self.lib.set_level.argtypes = [c.c_float]
        self.lib.set_level.restype = None
        self.lib.begin.argtypes = [path_type,c.c_double,c.c_double,c.c_float,c.c_int]
        self.lib.close_audio.restype = self.lib.stop.restype = None
        self.lib.done.argtypes = self.lib.stop.argtypes = self.lib.close_audio.argtypes = []

    def path(self, path):
        return str(path) if os.name=='nt' else os.fsencode(path)

    def duration(self, path):
        return self.lib.duration(self.path(path))

    def start(self, clip, offset, volume, test=False):
        if not 0<=offset<clip['length'] or not 0<=volume<=1:
            raise ValueError('Invalid playback range or volume')
        code = self.lib.begin(self.path(clip['source']),clip['start']+offset,
                              clip['length']-offset,volume,int(test))
        if code<0:
            raise RuntimeError(f'Audio error {code} on {clip["title"]}')
        return code

    def level(self, value):
        self.lib.set_level(value)

    def poll(self):
        return 0 if self.lib.done() else None

    def stop(self):
        self.lib.stop()

    def close(self):
        self.lib.close_audio()


def catalogue(game, audio, verify=False, root=ROOT):
    raw=json.loads((root/'station.json').read_text(encoding='utf-8'))
    clips=raw['clips']
    paths={}
    for name,digest in raw['files'].items():
        if not re.fullmatch(r'[0-9]{3}\.(flac|mp3)',name):
            raise ValueError('Invalid bank filename')
        path=root/'bank'/name
        if not path.is_file():
            raise FileNotFoundError(path)
        if verify and hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
            raise ValueError(f'Changed audio file {name}')
        paths[name]=path
    def resolve(clip):
        clip['source']=paths[clip.pop('file')]
        for variant in ('plain','after'):
            if variant in clip:
                resolve(clip[variant])
    for key,clip in list(clips.items()):
        if 'stock' not in clip:
            resolve(clip)
            continue
        name=clip.pop('stock')
        if not re.fullmatch(r'(radionv|radio/licensed)/[A-Za-z0-9_]+\.mp3',name):
            raise ValueError('Invalid stock track name')
        song = game/'Data'/'Sound'/'songs'/name
        if not song.is_file() and os.name!='nt':
            song = game/'Data'/'sound'/'songs'/name
        length=audio.duration(song) if song.is_file() else -1
        if not 1<length<1800:
            del clips[key]
        else:
            clip.update(source=song,length=length)
    if verify:
        checked={}
        def test(clip):
            path=clip['source']
            if path not in checked:
                checked[path]=audio.duration(path)
            end=clip['start']+clip['length']
            if not math.isfinite(end) or checked[path]+.2<end:
                raise ValueError(f'{path.name} duration {checked[path]} needs {end}')
            audio.start(clip,0,1,test=True)
            for mode in ('plain','after'):
                if mode in clip:
                    test(clip[mode])
        for item in clips.values():
            test(item)
        print('Verified',len(paths),'packaged audio files and',len(clips),'available blocks',flush=True)
    return clips
