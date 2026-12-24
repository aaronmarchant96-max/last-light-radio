"""Build Ruby's island conversation and matching host barks for Mercer Landing."""
from pathlib import Path
import hashlib
import json
import shutil
import struct
import subprocess
import sys
import zlib

from build_listener import group, pack, record, sub
from build_island import load_records
from build_studio import MASTERS as BASE, GREETING, ref
from llr_records import fields, records

MOD = Path('mods/Last Light - Mercer Landing')
LAB = MOD / 'LLRStudio.esp'
ISLAND = MOD / 'LastLightIsland.esp'
KIT_VISIT = MOD / 'LLRKitVisit.esp'
YUP = Path('mods/YUPTTW 13.9.1/YUPTTW.esm')
PLUGIN = 'LLRRubyVisit.esp'
MASTERS = [m + '.esm' for m in BASE] + [LAB.name, ISLAND.name, KIT_VISIT.name]
LOCAL = len(MASTERS) << 24
KIT = (MASTERS.index(ISLAND.name) << 24) | 0x803
RUBY = (MASTERS.index(ISLAND.name) << 24) | 0x804
QUEST = LOCAL | 0x800
BARK_QUEST = LOCAL | 0x801
KIT_VOICE = LOCAL | 0x830
RUBY_VOICE = LOCAL | 0x831
HELLO, GOODBYE = 0xD2, 0xD4
SCRIPT = json.loads(Path(__file__).with_name('studio').joinpath('ruby_visit.json').read_text())
TOPICS = {key: LOCAL + 0x810 + i for i, (key, q, _) in enumerate(SCRIPT) if q}
MAIN = ['Air', 'Band', 'Home', 'Call', 'Quiet', 'Bye']
BRANCH = {'Home': ['Len'], 'Len': ['First']}
EXIT = {'Quiet', 'Bye'}
VOICE = {'Kit': 'LLRKitVoice', 'Ruby': 'LLRRubyVoice'}
PINNED = {
    ISLAND: 'f5c8b76605e216987d7bf9b735f5d065a4ecd97854288c46e9bc843663fc393c',
    KIT_VISIT: 'ec1e5acca251f4a760656501b78dd9733c5bbb6afd1764ad4f1a80b2579db608',
    LAB: 'aea743d25ab53933c0047c0c8570566b19da9b693bc1f070c871e4169f1dabfe',
}
ISLAND_SELF = 0x0E
ISLAND_INDEX = MASTERS.index(ISLAND.name)
HOST_FORM_TAGS = {b'VTCK', b'RNAM', b'CNAM', b'HNAM', b'ENAM', b'PNAM', b'PKID', b'TPLT', b'SCRI'}
TOPIC_CRC = {HELLO: 0x5203E6DE, GOODBYE: 0xEA214DB3}

# Gentle close-conversation polish for Ruby's remaining visit lines.
DIRECT_EQ = (
    'highpass=f=85,equalizer=f=260:t=q:w=1.2:g=-1.8,'
    'treble=g=2.0:f=3200,alimiter=limit=0.88:level=0:latency=1'
)

# v2 Len take pauses at 4.30-4.57s, before "Then he'd wait".
BREAKS = {
    'Len': ("Then he'd wait", 4.32, 4.55),
}

# Out-of-conversation lines reuse the installed greeting and goodbye takes.
BARKS = [
    ('Kit', 'Day', HELLO, 'Well, come on in. Kit Mercer. I\'d offer you a chair, but I see you\'ve already met the one Ruby keeps in the middle of the floor.', 0x920),
    ('Kit', 'Night', HELLO, 'Easy on that bottom step, friend. Ruby\'s asleep. You want some coffee?', 0x921),
    ('Kit', 'Bye', GOODBYE, 'Take care going down that pier. Third board from the end\'s got a little ambition.', 0x922),
    ('Ruby', 'Day', HELLO, 'Well, look who made it! I\'m Ruby. You hungry?', 0x923),
    ('Ruby', 'Night', HELLO, 'Oh, you can\'t sleep either? Well, come on in, honey.', 0x924),
    ('Ruby', 'Bye', GOODBYE, 'Pull the door till you hear it click, honey.', 0x925),
]


def links(key):
    if key in EXIT:
        return []
    return BRANCH.get(key, []) + [t for t in MAIN if t != key]


def segments(i):
    key, _, line = SCRIPT[i]
    if key not in BREAKS:
        return [(line, 0, None)]
    prefix, end, start = BREAKS[key]
    j = line.index(prefix)
    return [(line[:j].rstrip(), 0, end), (line[j:], start, None)]


def voice_path(i, part):
    key, question, _ = SCRIPT[i]
    topic = 'RV' + key if question else 'GREETING'
    return Path('sound/Voice') / PLUGIN / VOICE['Ruby'] / f'RubyVisit_{topic}_{0x900 + i:08X}_{part}.ogg'


def bark_path(who, topic, fid):
    return Path('sound/Voice') / PLUGIN / VOICE[who] / f'LLRHostBark_{topic}_{fid:08X}_1.ogg'


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def remap_topic(src_plugin, topic_id, quest, expect_crc=None):
    """Carry forward a winning topic and attach this plugin's quest."""
    src_masters = []
    body = None
    for tag, fid, _, _, data in records(src_plugin, 'TES4 DIAL'):
        if tag == 'TES4':
            src_masters = [v[:-1].decode() for k, v in fields(data) if k == 'MAST']
        elif tag == 'DIAL' and fid == topic_id:
            body = data
    if body is None:
        raise ValueError(f'Missing topic 0x{topic_id:08X} in {src_plugin}')
    if expect_crc is not None and zlib.crc32(body) != expect_crc:
        raise ValueError(f'Review topic 0x{topic_id:08X} in {src_plugin} before rebuilding')
    src_local_idx = len(src_masters)
    our = [name.lower() for name in MASTERS]
    idx_map = {idx: our.index(name.lower()) for idx, name in enumerate(src_masters)}
    idx_map[src_local_idx] = our.index(src_plugin.name.lower())

    rebuilt = []
    inserted = False
    for tag, val in fields(body):
        if tag == 'QSTI':
            fid = struct.unpack('<I', val)[0]
            hi = fid >> 24
            if hi not in idx_map:
                raise ValueError(f'Unmapped QSTI master index 0x{hi:02X} on 0x{fid:08X}')
            val = ref((idx_map[hi] << 24) | (fid & 0x00FFFFFF))
        elif tag == 'FULL' and not inserted:
            rebuilt.append(sub(b'QSTI', ref(quest)))
            inserted = True
        rebuilt.append(sub(tag.encode(), val))
    assert inserted, f'Topic 0x{topic_id:08X} missing FULL subrecord'
    return b''.join(rebuilt)


def remap_greeting(src_plugin):
    return remap_topic(src_plugin, GREETING, QUEST)


def remap_island_fid(value):
    fid = struct.unpack('<I', value)[0]
    if fid >> 24 == ISLAND_SELF:
        fid = (ISLAND_INDEX << 24) | (fid & 0x00FFFFFF)
    return ref(fid)


def remap_host(body, voice):
    """Copy an island NPC into this plugin's master list and set the visit voice."""
    out = bytearray()
    pos = 0
    found = False
    while pos < len(body):
        tag, size = struct.unpack_from('<4sH', body, pos)
        val = body[pos + 6:pos + 6 + size]
        if tag == b'CNTO' and size >= 4:
            val = remap_island_fid(val[:4]) + val[4:]
        elif tag in HOST_FORM_TAGS and size >= 4:
            val = remap_island_fid(val[:4]) + val[4:]
        if tag == b'VTCK':
            val = ref(voice)
            found = True
        out += sub(tag, val)
        pos += 6 + size
    assert found, 'NPC missing VTCK'
    return bytes(out)


def response(i, previous=0):
    key, _, _ = SCRIPT[i]
    data = sub(b'DATA', pack('4B', 0, 0, int(key in EXIT), 0))
    data += sub(b'QSTI', ref(QUEST)) + sub(b'PNAM', ref(previous))
    for part, (line, _, _) in enumerate(segments(i), 1):
        assert len(line.encode('ascii')) <= 149, f'{key} part {part} exceeds 149 bytes'
        data += sub(b'TRDT', pack('6I', 0, 50, 0, part, 0, 1))
        data += sub(b'NAM1', line) + sub(b'NAM2', '') + sub(b'NAM3', '')
    data += sub(b'CTDA', pack('If5I', 0, 1.0, 72, RUBY, 0, 0, 0))
    if key in ('Day', 'Night'):
        data += sub(b'CTDA', pack('If5I', 0x60 if key == 'Day' else 0x80, 6.0, 18, 0, 0, 0, 0))
    for target in links(key):
        data += sub(b'TCLT', ref(TOPICS[target]))
    empty = sub(b'SCHR', bytes(18) + bytes([1, 0]))
    return record(b'INFO', LOCAL + 0x900 + i, data + empty + sub(b'NEXT', b'') + empty)


def bark_response(who, key, line, fid):
    actor = KIT if who == 'Kit' else RUBY
    data = sub(b'DATA', pack('4B', 0, 0, 0, 0))
    data += sub(b'QSTI', ref(BARK_QUEST)) + sub(b'PNAM', ref(0))
    data += sub(b'TRDT', pack('6I', 0, 50, 0, 1, 0, 1))
    data += sub(b'NAM1', line) + sub(b'NAM2', '') + sub(b'NAM3', '')
    data += sub(b'CTDA', pack('If5I', 0, 1.0, 72, actor, 0, 0, 0))
    if key in ('Day', 'Night'):
        data += sub(b'CTDA', pack('If5I', 0x60 if key == 'Day' else 0x80, 6.0, 18, 0, 0, 0, 0))
    empty = sub(b'SCHR', bytes(18) + bytes([1, 0]))
    return record(b'INFO', LOCAL + fid, data + empty + sub(b'NEXT', b'') + empty)


def vtyp(fid, edid, flags):
    return record(b'VTYP', fid, sub(b'EDID', edid) + sub(b'DNAM', bytes([flags])))


def host_npc(local, voice, edid, old_voice):
    tag, body = load_records(ISLAND, {0x0E000000 | local})[0x0E000000 | local]
    actor = dict(fields(body))
    assert tag == b'NPC_' and actor['EDID'] == edid and actor['VTCK'] == ref(old_voice)
    return record(b'NPC_', (ISLAND_INDEX << 24) | local, remap_host(body, voice))


def build():
    for path, digest in PINNED.items():
        if sha256(path) != digest:
            raise ValueError(f'Review {path} before rebuilding')
    greeting = remap_greeting(KIT_VISIT)
    dialog = record(b'DIAL', GREETING, greeting)
    dialog += group(GREETING, 7, response(0) + response(1, LOCAL + 0x900))
    for i, (key, question, _) in enumerate(SCRIPT):
        if not question:
            continue
        topic = sub(b'EDID', 'RV' + key) + sub(b'QSTI', ref(QUEST)) + sub(b'FULL', question)
        topic += sub(b'PNAM', pack('f', 80.0 - i)) + sub(b'DATA', bytes(2))
        dialog += record(b'DIAL', TOPICS[key], topic) + group(TOPICS[key], 7, response(i))

    hello = record(b'DIAL', HELLO, remap_topic(YUP, HELLO, BARK_QUEST, TOPIC_CRC[HELLO]))
    hello += group(HELLO, 7, b''.join(
        bark_response(who, key, line, fid) for who, key, topic, line, fid in BARKS if topic == HELLO
    ))
    goodbye = record(b'DIAL', GOODBYE, remap_topic(YUP, GOODBYE, BARK_QUEST, TOPIC_CRC[GOODBYE]))
    goodbye += group(GOODBYE, 7, b''.join(
        bark_response(who, key, line, fid) for who, key, topic, line, fid in BARKS if topic == GOODBYE
    ))

    quest = sub(b'EDID', 'RubyVisit') + sub(b'DATA', pack('BB6x', 1, 88))
    bark = sub(b'EDID', 'LLRHostBark') + sub(b'DATA', pack('BB6x', 1, 88))
    npcs = host_npc(0x803, KIT_VOICE, b'LLRIslandKit\0', 0x19FD2)
    npcs += host_npc(0x804, RUBY_VOICE, b'LLRIslandRuby\0', 0x19FD5)
    voices = vtyp(KIT_VOICE, VOICE['Kit'], 0x01) + vtyp(RUBY_VOICE, VOICE['Ruby'], 0x03)
    body = group(b'VTYP', 0, voices) + group(b'NPC_', 0, npcs)
    body += group(b'DIAL', 0, dialog + hello + goodbye)
    body += group(b'QUST', 0, record(b'QUST', QUEST, quest) + record(b'QUST', BARK_QUEST, bark))
    count = 2 + 2 * (1 + len(TOPICS)) + len(SCRIPT) + 2 + 2 * 2 + len(BARKS) + 2 + 2
    header = sub(b'HEDR', pack('fII', 1.34, count, LOCAL + 0x926)) + sub(b'CNAM', 'Last Light Radio')
    for name in MASTERS:
        header += sub(b'MAST', name) + sub(b'DATA', bytes(8))
    return record(b'TES4', 0, header) + body


def encode(src, dst, eq):
    dst.parent.mkdir(parents=True, exist_ok=True)
    cmd = ['ffmpeg', '-v', 'error', '-xerror', '-i', str(src)]
    if eq:
        cmd += ['-af', eq]
    cmd += ['-ar', '24000', '-ac', '1', '-c:a', 'libvorbis', '-q:a', '8', str(dst)]
    subprocess.run(cmd, check=True)


def check_audio(path):
    result = subprocess.check_output(
        ['ffmpeg', '-v', 'error', '-xerror', '-i', str(path), '-f', 's16le', '-']
    )
    assert len(result) > 24000


def check(root):
    path = root / PLUGIN
    assert path.read_bytes() == build()
    rows = list(records(path, 'DIAL INFO QUST VTYP NPC_'))
    ids = [i for _, i, *_ in rows]
    assert len(ids) == len(set(ids))
    assert GREETING in ids and HELLO in ids and GOODBYE in ids
    assert KIT_VOICE in ids and RUBY_VOICE in ids

    (g_data,) = [data for t, fid, _, _, data in rows if t == 'DIAL' and fid == GREETING]
    qstis = {struct.unpack('<I', v)[0] for k, v in fields(g_data) if k == 'QSTI'}
    kit_q = (MASTERS.index(KIT_VISIT.name) << 24) | 0x800
    studio_q = (MASTERS.index(LAB.name) << 24) | 0x801
    assert studio_q in qstis and kit_q in qstis and QUEST in qstis

    reached = set(MAIN)
    for key in MAIN + ['Len']:
        reached.update(links(key))
    assert reached == set(TOPICS)

    for t, n, _, groups, data in rows:
        if t == 'NPC_':
            actor = dict(fields(data))
            items = []
            packages = []
            pos = 0
            while pos < len(data):
                tag, size = struct.unpack_from('<4sH', data, pos)
                val = data[pos + 6:pos + 6 + size]
                if tag == b'CNTO':
                    items.append(struct.unpack_from('<I', val)[0])
                elif tag == b'PKID':
                    packages.append(struct.unpack_from('<I', val)[0])
                pos += 6 + size
            assert all(fid >> 24 != ISLAND_SELF for fid in items + packages)
            if n == KIT:
                assert actor['VTCK'] == ref(KIT_VOICE)
                assert (ISLAND_INDEX << 24) | 0x80E in items
            elif n == RUBY:
                assert actor['VTCK'] == ref(RUBY_VOICE)
                assert (ISLAND_INDEX << 24) | 0x80F in items
        if t != 'INFO':
            continue
        tags = list(fields(data))
        if n >= LOCAL + 0x920:
            who, key, topic, line, fid = next(row for row in BARKS if LOCAL + row[4] == n)
            assert groups[-1][1] == topic
            assert b' '.join(v[:-1] for k, v in tags if k == 'NAM1') == line.encode()
            actor = KIT if who == 'Kit' else RUBY
            assert [v for k, v in tags if k == 'CTDA'][0] == pack('If5I', 0, 1.0, 72, actor, 0, 0, 0)
            check_audio(root / bark_path(who, 'HELLO' if topic == HELLO else 'GOODBYE', fid))
            continue
        i = n - LOCAL - 0x900
        key, _, txt = SCRIPT[i]
        assert groups[-1][1] == TOPICS.get(key, GREETING)
        assert b' '.join(v[:-1] for k, v in tags if k == 'NAM1') == txt.encode()
        assert [v for k, v in tags if k == 'CTDA'][0] == pack('If5I', 0, 1.0, 72, RUBY, 0, 0, 0)
        assert [v for k, v in tags if k == 'TCLT'] == [ref(TOPICS[x]) for x in links(key)]
        for part in range(1, len(segments(i)) + 1):
            check_audio(root / voice_path(i, part))


def kit_source(name):
    folder = MOD / 'sound/Voice/LLRKitVisit.esp/MaleOld01'
    return folder / name


if __name__ == '__main__':
    src, root = map(Path, sys.argv[1:])
    if str(src) == 'check':
        check(root)
    else:
        blob = build()
        root.mkdir(exist_ok=False)
        for i, (key, _, _) in enumerate(SCRIPT):
            for part, (_, start, end) in enumerate(segments(i), 1):
                dst = root / voice_path(i, part)
                trim_src = src / (key + '_ruby.wav')
                dst.parent.mkdir(parents=True, exist_ok=True)
                trim = ['-ss', str(start)] + (['-to', str(end)] if end else [])
                eq = None if key in ('Day', 'Night') else DIRECT_EQ
                cmd = ['ffmpeg', '-v', 'error', '-xerror', '-i', str(trim_src), *trim]
                if eq:
                    cmd += ['-af', eq]
                cmd += ['-ar', '24000', '-ac', '1', '-c:a', 'libvorbis', '-q:a', '8', str(dst)]
                subprocess.run(cmd, check=True)
        # Bark audio is the same take as the matching conversation line.
        copies = [
            (root / voice_path(0, 1), root / bark_path('Ruby', 'HELLO', 0x923)),
            (root / voice_path(1, 1), root / bark_path('Ruby', 'HELLO', 0x924)),
            (root / voice_path(9, 1), root / bark_path('Ruby', 'GOODBYE', 0x925)),
        ]
        for src_ogg, dst in copies:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src_ogg, dst)
        kit_copies = [
            (kit_source('KitVisit_GREETING_00000900_1.ogg'), root / bark_path('Kit', 'HELLO', 0x920),
             kit_source('KitVisit_GREETING_00000900_1.lip')),
            (kit_source('KitVisit_GREETING_00000901_1.ogg'), root / bark_path('Kit', 'HELLO', 0x921),
             kit_source('KitVisit_GREETING_00000901_1.lip')),
            (kit_source('KitVisit_KVBye_0000090B_1.ogg'), root / bark_path('Kit', 'GOODBYE', 0x922),
             kit_source('KitVisit_KVBye_0000090B_1.lip')),
        ]
        for src_ogg, dst, src_lip in kit_copies:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src_ogg, dst)
            shutil.copyfile(src_lip, dst.with_suffix('.lip'))
        (root / PLUGIN).write_bytes(blob)
        check(root)
    print('Validated', sum(len(segments(i)) for i in range(len(SCRIPT))), 'voice files and', len(TOPICS), 'topics')
