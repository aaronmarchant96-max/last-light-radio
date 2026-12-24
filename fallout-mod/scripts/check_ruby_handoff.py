"""Read-only check of the installed lighthouse actor and conversation baseline."""
from pathlib import Path
from struct import unpack
import sys
from llr_records import records, fields

root = Path(sys.argv[1])
profile = root / 'profiles/TTW-LLR-Mercer-Landing/plugins.txt'
active = [line.strip() for line in profile.read_text(encoding='utf-8-sig').splitlines() if line.strip() and not line.startswith('#')]
mod = root / 'mods/Last Light - Mercer Landing'
island, visit, ruby = 'LastLightIsland.esp', 'LLRKitVisit.esp', 'LLRRubyVisit.esp'
assert active.index(island) < active.index('LLRStudio.esp') < active.index(visit) < active.index(ruby)

def lookup(path, tag, local):
    (item,) = [(fid, dict(fields(body))) for kind,fid,_,_,body in records(path, tag + ' DIAL CELL WRLD VTYP NPC_')
               if kind == tag and fid & 0xffffff == local]
    return item

base, ruby_npc = lookup(mod/island, 'NPC_', 0x804)
kit_base, kit_npc = lookup(mod/island, 'NPC_', 0x803)
actor, placed = lookup(mod/island, 'ACHR', 0x825)
assert ruby_npc['EDID'] == b'LLRIslandRuby\0'
assert kit_npc['EDID'] == b'LLRIslandKit\0'
assert unpack('<I', placed['NAME'])[0] == base
assert unpack('<I', ruby_npc['VTCK'])[0] == 0x19fd5
assert unpack('<I', kit_npc['VTCK'])[0] == 0x19fd2
_, vtyp = lookup(root/'mods/Tale of Two Wastelands/FalloutNV.esm', 'VTYP', 0x19fd5)
assert vtyp['EDID'] == b'FemaleOld01\0'
greeting, _ = lookup(mod/visit, 'DIAL', 0xc8)
assert greeting == 0xc8

# Winning host voices live on the Ruby visit override.
_, ruby_over = lookup(mod/ruby, 'NPC_', 0x804)
_, kit_over = lookup(mod/ruby, 'NPC_', 0x803)
ruby_voice = unpack('<I', ruby_over['VTCK'])[0]
kit_voice = unpack('<I', kit_over['VTCK'])[0]

def inventory(path, local):
    (body,) = [data for kind,fid,_,_,data in records(path, 'NPC_') if kind == 'NPC_' and fid & 0xffffff == local]
    items, packages = [], []
    pos = 0
    while pos < len(body):
        tag, size = unpack('<4sH', body[pos:pos+6])
        val = body[pos+6:pos+6+size]
        if tag == b'CNTO':
            items.append(unpack('<I', val[:4])[0])
        elif tag == b'PKID':
            packages.append(unpack('<I', val[:4])[0])
        pos += 6 + size
    return items, packages

kit_items, kit_packages = inventory(mod/ruby, 0x803)
ruby_items, ruby_packages = inventory(mod/ruby, 0x804)
assert 0x0F00080E in kit_items and 0x0E00080E not in kit_items
assert 0x0F00080F in ruby_items and 0x0E00080F not in ruby_items
assert kit_packages and all(fid >> 24 == 0x0F for fid in kit_packages)
assert ruby_packages and all(fid >> 24 == 0x0F for fid in ruby_packages)
_, ruby_type = lookup(mod/ruby, 'VTYP', ruby_voice & 0xffffff)
_, kit_type = lookup(mod/ruby, 'VTYP', kit_voice & 0xffffff)
assert ruby_type['EDID'] == b'LLRRubyVoice\0'
assert kit_type['EDID'] == b'LLRKitVoice\0'
hello, _ = lookup(mod/ruby, 'DIAL', 0xd2)
assert hello == 0xd2
print(
    f'Ruby base {base:08X} placed {actor:08X} LLRRubyVoice. '
    f'Kit {kit_base:08X} LLRKitVoice. Kit GREETING {greeting:08X} present.'
)
