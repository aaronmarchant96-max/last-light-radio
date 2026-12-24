"""Local Last Light scheduler. Run from TTW, as for play.py."""
import hashlib
import json
import math
import os
from pathlib import Path
import random
import signal
import subprocess
import sys
import time
import wave

import play
import frank_radio
import artist_radio

ROOT = Path(__file__).resolve().parent
HISTORY = ROOT / 'rotation.json'
CONTEXT = ROOT / 'editor.json'
EDITION = {'0': ('cue.txt', '09066de35a30e1b2156c715fc0eb8119d1f5db8d2b6dabf9910aea4a7cfeabc2', 175905298),
           '1': ('AfterMidnight/cue.txt', '25b1b2c9a3d33c57cf60ec13da38e17b1920d8713cdb3d0d133c75baae6c75e0', 101017503)}
# Zero-based cue ranges. The middle index names the record across both shifts.
MUSIC = {'0': [(3,4,5),6,7,(9,10,10),(12,13,13),14,15,19,(22,23,24),25,
               27,28,(30,31,31),32,(33,34,34),35,(36,37,37)],
         '1': [4,7,10,(11,12,12),16,19,(20,21,21),(24,25,27),28]}
# category, first, last, minimum days between plays, hour window, required evidence
TALK = {'0': [('ident',20,20,0,0,24,{}),('ad',16,16,0,0,24,{}),
              ('ad',17,17,0,0,24,{}),('feature',1,1,3,18,24,{}),
              ('feature',18,18,3,18,24,{}),('feature',21,21,7,18,24,{}),
              ('news',2,2,2,0,24,{'mansion_report':'current'}),
              ('news',8,8,3,0,24,{'ferry_report':'current'})],
        '1': [('ident',1,1,0,0,6,{}),('feature',2,3,2,0,2,{}),
              ('feature',5,6,2,0,6,{}),('feature',8,9,14,0,6,{}),
              ('feature',14,15,2,0,6,{}),('feature',17,18,2,0,6,{}),
              ('feature',22,23,7,0,6,{}),('feature',29,30,2,5,6,{}),
              ('news',13,13,3,0,6,{'ferry_report':'current'})]}
# Minutes of active broadcast between opportunities, independent of song count.
CADENCE = {'ident':(15,25),'feature':(8,16),'news':(20,35)}

# Keep the original masters and Kit overlay intact for archival playback.
RETIRED = {'0-30', '1-7', '0-12', '0-17', '0-alberta', '1-alberta'}  # Under Forgiving Skies, My Atomic Sweetheart, 0-17 stock ad montage, Raise One High Alberta (replaced by Wind Coming Off the Ridge)

def catalogue():
    clips = {}
    for key,(file,digest,frames) in EDITION.items():
        raw = (ROOT/file).read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError('Cue sheet changed: '+file)
        with wave.open(play.tracks[key]) as w:
            if (w.getnframes(),w.getframerate(),w.getnchannels(),w.getsampwidth()) != (frames,44100,1,2):
                raise ValueError('Master changed: '+key)
        rows = [line.rsplit(' ',2) for line in raw.decode().splitlines()]
        def add(kind,a,b,title,days=0,lo=0,hi=24,needs=None):
            start = float(rows[a][1])
            end = sum(map(float,rows[b][1:]))
            if not 0 <= start < end <= frames/44100:
                raise ValueError(title)
            clips[f'{key}-{a}'] = dict(key=key,kind=kind,title=title,start=start,
                length=end-start,days=days,lo=lo,hi=hi,needs=needs or {})
        for span in MUSIC[key]:
            a,n,b = span if isinstance(span,tuple) else (span,span,span)
            add('music',a,b,rows[n][0])
        for kind,a,b,days,lo,hi,needs in TALK[key]:
            add(kind,a,b,rows[a][0],days,lo,hi,needs)
    ferry = ROOT / 'Artists/blackwater.wav'
    with wave.open(str(ferry)) as audio:
        ferry_length=audio.getnframes()/audio.getframerate()
        for key in EDITION:
            clips[key+'-ferry'] = dict(key=key,kind='music',title='Blackwater Ferry',performer='Lindon Kelly',
                start=0.0,length=ferry_length,days=0,lo=0,hi=24,needs={},source=str(ferry))
    marsh=ROOT/'Lindon/marsh.wav'
    with wave.open(str(marsh)) as audio:
        duration=audio.getnframes()/audio.getframerate()
    for key in EDITION:
        clips[key+'-marsh']=dict(key=key,kind='music',title='The Marsh Takes',
            performer='Lindon Kelly',start=0.,length=duration,days=0,lo=0,hi=24,
            needs={},source=str(marsh))
    glasses = ROOT / 'Glasses/soft.wav'
    if glasses.is_file():
        with wave.open(str(glasses)) as audio:
            duration = audio.getnframes() / audio.getframerate()
        clips['0-glasses'] = dict(key='0',kind='feature',title='Kit and Ruby - The Glasses',
            start=0.0,length=duration,days=7,lo=6,hi=24,needs={},source=str(glasses))
    # The approved glasses take already has a history key and its own source.
    bank = ROOT/'Mercers'
    index = bank/'index.json'
    if index.is_file():
        with index.open() as stream:
            entries = json.load(stream)
        for num, title, length in entries:
            source = bank/f'{num:03}.mp3'
            if source.is_file():
                clips[f'couple-{num}'] = dict(key='0',kind='couple',title=title,
                    start=0.0,length=length,days=90 if num>=96 else 30 if num>=91 else 7,
                    lo=6,hi=24,needs={},source=str(source),family=num>=96)
        if '0-glasses' in clips:
            clips['0-glasses']['kind']='couple'
    # Preserve the existing daytime ID key and rotation history.
    daytime=ROOT/'KitDay/kit31.wav'
    if daytime.is_file():
        with wave.open(str(daytime)) as recording:
            clips['0-20'].update(source=str(daytime),start=0.0,
                length=recording.getnframes()/recording.getframerate(),
                title='Last Light ident - Kit 3.1')
    # Ruby joins Kit in the evening. The solo recordings belong to After Midnight.
    for name in ('short','classic','road','together'):
        path=ROOT/'MidnightIDs'/(name+'.wav')
        if path.is_file():
            with wave.open(str(path)) as recording:
                length=recording.getnframes()/recording.getframerate()
            duo=name=='together'
            clips['id-'+name]=dict(key='0' if duo else '1',kind='ident',
                title='Darkest of Nights - '+name,start=0.0,length=length,
                days=0,lo=18 if duo else 0,hi=24 if duo else 6,needs={},source=str(path))
    # Overlay only presenter blocks. Preserve cue IDs and playback history.
    bank=ROOT/'Kit31'
    manifest=json.loads((bank/'ready.json').read_text())
    from Kit31.map import talk, songs, pairs
    assert set(manifest)==set(talk)|set(songs)|set(pairs)|{'0-3','0-17'}
    for i,(file,duration,lead) in manifest.items():
        path=bank/file
        if not path.is_file():
            raise FileNotFoundError(path)
        clips[i].update(start=0,length=duration,source=str(path),lead=lead)
    # Ruby owns the mailbag. Keep the old Kit master intact for rollback.
    path=ROOT/'Letters/tracks.wav'
    with wave.open(str(path)) as audio:
        clips['0-21'].update(source=str(path),length=audio.getnframes()/audio.getframerate(),
                             presenter='Ruby Mercer')
    spot = ROOT/'Salisbury/spot.wav'
    if spot.is_file():
        with wave.open(str(spot)) as recording:
            duration = recording.getnframes()/recording.getframerate()
        clips['ad-salisbury'] = dict(key='0',kind='ad',title='Salisbury Steak',
            source=str(spot),start=0.,length=duration,days=0,lo=6,hi=24,
            needs={})
    craterside = ROOT/'Ads/craterside.wav'
    if craterside.is_file():
        with wave.open(str(craterside)) as recording:
            duration = recording.getnframes()/recording.getframerate()
        clips['ad-craterside'] = dict(key='0',kind='ad',title='Craterside Supply',
            source=str(craterside),start=0.,length=duration,days=0,lo=6,hi=24,
            needs={})
    # Share the song title across shifts so the rotation remembers both versions.
    for key, edition, lo, hi in [('0','day',6,24),('1','night',0,6)]:
        record = ROOT/('StudioEdits' if key=='0' else 'VelvetValentines')/(edition+'.wav')
        if record.is_file():
            with wave.open(str(record)) as audio:
                duration = audio.getnframes()/audio.getframerate()
            clips[key+'-velvet'] = dict(key=key,kind='music',title="My Heart's Got No Discretion",
                source=str(record),start=0.,length=duration,days=0,lo=lo,hi=hi,needs={})
    for stem, title in (
        ('Neon', 'When the Neon Comes On'),
        ('TickTock', 'Tick-Tock Baby'),
        ('Tickets', 'Two Tickets Tomorrow'),
        ('Nail', 'Pass Me Another Nail'),
        ('BlamCo', 'BlamCo Jingle'),
    ):
        path = ROOT/'Latest'/(stem+'.wav')
        with wave.open(str(path)) as audio:
            duration = audio.getnframes()/audio.getframerate()
        kind = 'ad' if stem == 'BlamCo' else 'music'
        clips['0-'+stem] = dict(key='0', kind=kind, title=title,
            source=str(path), start=0., length=duration, days=0, lo=6, hi=24, needs={})
    road = ROOT.parent/'music-inbox/Rubicon-Ramblers/That-Old-Road-OBS.flac'
    clips['0-road'] = dict(key='0', kind='music', title="That Old Road's Got Him by the Collar",
        source=str(road), start=0., length=212.16, days=0, lo=6, hi=24, needs={})
    path = ROOT/'StudioEdits/Ruby-Mercer-Live.wav'
    with wave.open(str(path)) as audio:
        duration = audio.getnframes()/audio.getframerate()
    clips['ruby-live'] = dict(key='0', kind='special', title='Mama Gave Me a Name - Ruby Mercer',
        source=str(path), start=0., length=duration, days=24, lo=19, hi=22, needs={})
    artist_radio.register(clips,ROOT/'Artists')
    for key in RETIRED:
        clips.pop(key, None)
    # Preserve the full versions and their IDs so an in-flight show can resume.
    for i in (*songs, *pairs):
        if i in clips:
            start,length,*_=songs[pairs.get(i,i)]
            c=clips[i]
            c['plain']=dict(c,source=str(ROOT/'DayMaster.wav'),start=start,length=length)
            if pairs.get(i,i)=='0-22':
                c['closing']=True
                c['after']=dict(c,start=c['lead'],length=c['length']-c['lead'])
    # The banter overlaps the fiddle. Use the unmixed record, never trim that mix.
    sky=bank/'sky.mp3'
    # 8,513,280 decoded frames at 44.1 kHz, excluding MP3 padding.
    clips["0-3"]["plain"]=dict(clips["0-3"],source=str(sky),length=8513280/44100)
    clips['0-3']['closing']=True
    for key,lead in [('0',14.81),('1',16.29)]:
        c=clips[key+'-velvet']
        c['lead']=lead
        c['plain']=dict(c,start=lead,length=c['length']-lead)
        # Ferry build has 0.48s after Kit, 0.85s after the song and 0.75s trailing.
        c=clips[key+'-ferry']
        c['closing']=True
        c['lead']=12.65+.48
        c['plain']=dict(c,start=c['lead'],length=c['length']-c['lead']-13.75-.75)
    # Use the locally installed TTW music. Lengths are decoded 44.1 kHz frames.
    licensed = Path('mods/Tale of Two Wastelands/sound/songs/radio/licensed')
    for name, title, frames in (
        ('inkspots_idont', "I Don't Want to Set the World on Fire", 8123904),
        ('inkspots_maybe', 'Maybe', 7511040),
        ('ellafitzgerald_into', 'Into Each Life Some Rain Must Fall', 8240256),
    ):
        path = licensed / f'mus_{name}.mp3'
        if path.is_file():
            clips['1-'+name] = dict(key='1', kind='music', title=title, source=str(path),
                                     start=0., length=frames/44100, days=0, lo=0, hi=6, needs={})
    path=ROOT/'Bruce/one-more-number.wav'
    with wave.open(str(path)) as audio:
        length=audio.getnframes()/audio.getframerate()
    for shift in ('0','1'):
        clips[shift+'-bruce-live']=dict(key=shift,kind='music',title="I've Got One More Number",
            source=str(path),start=0.,length=length,days=0,lo=0,hi=24,needs={'bruce':True})
    if (ROOT/'RecordRoom/index.json').is_file():
        artist_radio.register(clips,ROOT/'RecordRoom')
    songs = ROOT / 'December18'
    for folder, name, title, performer in (
        (ROOT/'Kylar', 'stanley', 'Bring Stanley Home', 'Kylar Kennedy'),
        (ROOT/'Kylar', 'ridge', 'Wind Coming Off the Ridge', 'Kylar Kennedy'),
        (songs, 'wind', "Don't Answer the Wind", 'Lindon Kelly with Debbie Miller'),
        (songs, 'sun', 'Somewhere the Sun Still Shines', 'The Velvet Valentines'),
    ):
        path = folder / (name + '.wav')
        with wave.open(str(path)) as audio:
            length = audio.getnframes() / audio.getframerate()
        for shift in ('0', '1'):
            clips[shift+'-'+name] = dict(key=shift, kind='music', title=title,
                performer=performer, source=str(path), start=0., length=length,
                days=0, lo=0, hi=24, needs={})
    path = songs / 'margaret.wav'
    with wave.open(str(path)) as audio:
        length = audio.getnframes() / audio.getframerate()
    song = clips['0-sun']
    clips['artist-margaret'] = dict(song, artist='margaret', record='0-sun',
        source=str(path), length=length, lead=length-song['length'])
    relay = ROOT/'RelayTrio'
    for rid, fname, title, lo, hi in (
        ('relay-ridge', 'ridge.wav', 'Three Clicks from the Ridge', 20, 24),
        ('relay-crates', 'crates.wav', 'Crates for the Westbound', 6, 22),
        ('relay-switchhouse', 'switchhouse.wav', 'Snow off the Switchhouse', 17, 24),
    ):
        rpath = relay / fname
        if rpath.is_file():
            with wave.open(str(rpath)) as audio:
                rlen = audio.getnframes() / audio.getframerate()
            clips[rid] = dict(key='0', kind='couple', title=title,
                start=0.0, length=rlen, days=7, lo=lo, hi=hi,
                needs={}, source=str(rpath), family=False)
    lh = ROOT/'AfterMidnight/lighthouse.wav'
    if lh.is_file():
        with wave.open(str(lh)) as audio:
            llen = audio.getnframes() / audio.getframerate()
        clips['1-lighthouse'] = dict(key='1', kind='music', title='Lighthouse at Midnight',
            performer='Unknown', source=str(lh), start=0.0, length=llen,
            days=0, lo=0, hi=6, needs={})
    # Approved solo Kit + 1946 Shellac overnight edition (leaves 0-sun & artist-margaret untouched).
    sun_night = ROOT/'AfterMidnight/sun-night-shellac.wav'
    if sun_night.is_file() and '1-sun' in clips:
        with wave.open(str(sun_night)) as audio:
            snlen = audio.getnframes() / audio.getframerate()
        clips['1-sun'].update(source=str(sun_night), start=0.0, length=snlen)
    # Approved Danny Dean & The Sundowners (Comet Press, 1957) daytime intro/outro.
    kiss_day = ROOT/'Daytime/kiss-me-daytime.wav'
    if kiss_day.is_file() and '0-14' in clips:
        with wave.open(str(kiss_day)) as audio:
            kdlen = audio.getnframes() / audio.getframerate()
        clips['0-14'].update(source=str(kiss_day), start=0.0, length=kdlen,
            performer='Danny Dean & The Sundowners')
    # One shared history entry keeps the station break on a single cooldown.
    path=ROOT/'KeepingTrack/keeping-track.wav'
    if path.is_file():
        with wave.open(str(path)) as recording:
            assert recording.getparams()[:3]==(1,2,24000)
            length=recording.getnframes()/recording.getframerate()
        clips['id-keeping-track']=dict(key='0',both_shifts=True,kind='ident',
            title='Kit - Keeping Track',start=0.0,length=length,
            days=1,lo=0,hi=24,needs={},source=str(path))
    return clips

def bruce_hired(game,clock):
    from purity_radio import read
    load=read(game/'LastLightFrank.txt',clock)
    report=read(game/'LastLightBruce.txt',clock)
    return bool(load and report and load[0]==report[0] and report[1])

def current(s,clips):
    c=clips[s['now']]
    return c.get(s.get('cut'),c)

def listened(s,clips,tuned,player,active):
    # A clock jump or a late tune-in is not a completed exchange.
    i=s['now']
    c=clips.get(i,{})
    intro=c.get('kind')=='music' and 'plain' in c and not s.get('cut')
    if not intro and (c.get('kind')!='couple' or 'frank' in c):
        return
    if not tuned or not player or active!=s['serial'] or player.poll() is not None:
        s.pop('talk_start',None)
        return
    # Only a live player in this serial may start the receipt.
    if s['offset']<.8:
        s['talk_start']=active
    threshold=c['lead'] if intro else c['length']*.85
    if s.get('talk_start')==active and s['offset']>=threshold:
        if intro:
            s.setdefault('intro_heard',{})[c['title']]=active
        else:
            s.setdefault('talk_heard',{})[i]=active
        s.pop('talk_start',None)

def presentation(s,c,variant,allow,rng):
    title=c['title']
    previous=s.setdefault('hosted',{})
    last=s.setdefault('host_count',{})
    if variant or 'plain' not in c:
        previous[title]=bool(variant)
        return
    # One bare play between presentations, including day/night crossovers.
    # Start legacy histories with a clean pass. Waiting does not burn the gap.
    gap=23 if c['key']=='0' else 20
    hosted=(allow and not previous.get(title,True)
            and s['count']-last.get(title,-100)>=gap and (c['key']=='0' or rng.random()<.85))
    previous[title]=hosted
    if not hosted:
        s['cut']='plain'
        return
    last[title]=s['count']
    if 'after' in c and rng.random()<.5:
        s['cut']='after'
    if c.get('closing'):
        s['turn']=1  # keep a spoken ending clear of another break

def eligible(clip, ctx, clock, last):
    if not clip['lo'] <= clock%24 < clip['hi']:
        return False
    if last is not None and (clip['days']=='once' or (clip['days']>0 and clock-last < 24*clip['days'])):
        return False
    if 'bruce' in clip['needs']:
        return ctx.get('_bruce') is True
    if 'frank' in clip:
        return ctx.get('_frank_live') is True
    if not clip['needs']:
        return True
    return (ctx.get('verified') is True and ctx.get('from_hour',math.inf) <= clock
            < ctx.get('until_hour',-math.inf) and
            all(ctx.get(k)==v for k,v in clip['needs'].items()))

def initial():
    return dict(version=2,studio_edits=True,kit31=True,seed=os.urandom(16).hex(),clock=None,now=None,offset=0,seconds=0,songs=[],aired={},last={},count=0,
                ad_at=5,due={'ident':0,'feature':360,'news':240},turn=0,serial=0)

DINER = '0-16'
DINER_GAP = 72

def choose(s,clips,clock,ctx):
    if ctx.get('_water') and not s['turn'] and clips.get(s['now'],{}).get('kind')=='music':
        i,token=ctx['_water']
        s.pop('cut',None)
        s.pop('talk_start',None)
        s.update(now=i,offset=0,serial=s['serial']+1,turn=1,news_load=token)
        s['last'][i]=clock
        s['aired'][i]=s['serial']
        return
    key = '1' if clock%24 < 6 else '0'
    pool = {i:c for i,c in clips.items() if 'artist' not in c and c['kind'] not in ('serial','letter') and (c['key']==key or c.get('both_shifts')) and
            i not in ('0-marsh','1-marsh') and  # Alternate Blackwater Ferry take, including its artist intro.
            ('bruce' not in c['needs'] or not 6<=clock%24<18) and
            eligible(c,ctx,clock,s['last'].get(i)) and
            (not c.get('family') or (clock-s.get('family_last',-math.inf)>=21*24
             and ctx.get('len_status','missing')=='missing'))}
    # Start old rotations with a full break. Waiting in-game cannot skip it.
    if s['count'] < s.setdefault('diner_after',s['count']+DINER_GAP):
        pool.pop(DINER,None)
    rng = random.Random((s['seed']+str(s['serial'])))
    # Only daytime records count. Reserve one song of slack for an ad collision.
    tuned=ctx.get('_tuned',False)
    left=s.get('couple_left',2)
    allow=tuned and not s['turn']
    kind = 'music'
    if s['turn']==0:
        if s['count'] >= s['ad_at'] and key=='0':
            kind='ad'
        elif key=='0' and left<=0 and any(c['kind']=='couple' for c in pool.values()):
            kind='couple'
        elif ('ruby-live' in pool and ctx.get('_tuned') and
              clips.get(s['now'], {}).get('kind') == 'music' and
              not (ctx.get('verified') is True and ctx.get('from_hour', math.inf) <= clock
                   < ctx.get('until_hour', -math.inf) and ctx.get('len_status') == 'resolved')):
            # Keep her record between songs. The normal turn rule guarantees music next.
            kind='special'
        else:
            for k in sorted(s['due'],key=s['due'].get):
                if s['due'][k]<=s['seconds'] and any(c['kind']==k for c in pool.values()):
                    kind=k
                    break
    ids = [i for i,c in pool.items() if c['kind']==kind]
    if kind=='music':
        # Avoid a fixed cycle in the smaller night pool. Shared songs share history.
        banned = s['songs'][-min(12,max(1,len(ids)-2)):]
        ids = [i for i in ids if pool[i]['title'] not in banned] or ids
        if s.get('now')=='theta-3' and key+'-sun' in ids:
            ids=[key+'-sun']
    elif kind=='couple':
        ids=frank_radio.candidates(ids,pool,s)
        # Prefer unseen conversations. Once exhausted, mix up the least recent half.
        history=s.get('talk_heard',{}) if tuned and not any('frank' in pool[j] for j in ids) else s['aired']
        ids.sort(key=lambda i:history.get(i,-1))
        ids=[i for i in ids if i not in history] or ids[:max(1,len(ids)//2)]
    else:
        unheard = [i for i in ids if i not in s['last']]
        if unheard:
            ids=unheard
        elif len(ids)>1:
            ids.remove(max(ids,key=s['aired'].get))
    variant=None
    if kind=='couple' and tuned and rng.random()<.60 and not any('frank' in pool[j] for j in ids):
        records=[j for j,c in pool.items() if c['kind']=='music' and c['title'] not in s['songs'][-12:]
                 and not s.get('hosted',{}).get(c['title'],False)]
        variant=artist_radio.pick(s,clips,records,clock,ctx,rng)
    if variant:
        kind='music'
        i=clips[variant]['record']
    else:
        if kind=='music' and allow and key=='0' and rng.random()<.54:
            # Seek a ready intro only among songs outside the existing repeat window.
            ready=[j for j in ids if 'plain' in pool[j]
                   and s.get('hosted',{}).get(pool[j]['title']) is False
                   and s['count']+1-s.get('host_count',{}).get(pool[j]['title'],-100)>=23]
            unheard=[j for j in ready if pool[j]['title'] not in s.get('intro_heard',{})]
            ids=unheard or ready or ids
        i=rng.choice(ids)
        if (kind=='music' and key=='1' and allow and
                clips.get(s['now'],{}).get('kind')=='music' and
                not s.get('hosted',{}).get(pool[i]['title'],False)
                and s['count']-s.get('night_story',-100)>=4):
            variant=artist_radio.pick(s,clips,[i],clock,ctx,rng)
            if variant:
                s['night_story']=s['count']
    s.pop("cut",None)
    s.pop("talk_start",None)
    s.update(now=i,offset=0,serial=s['serial']+1,turn=int(kind!='music'))
    if kind=='music':
        s['songs']=(s['songs']+[pool[i]['title']])[-12:]
        s['count']+=1
        presentation(s,pool[i],variant,allow,rng)
        if key=='0':
            s['couple_left']=max(0,left-1)
    elif kind=='couple':
        if 'frank' not in pool[i]:
            s['artist_skip']=0
        s['frank_gap']=2 if 'frank' in pool[i] else max(0,s.get('frank_gap',0)-1)
        s['couple_left']=1 if 'frank' in pool[i] else rng.choice((2,3,3,3) if tuned else (1,2,2))
        if pool[i].get('family'):
            s['family_last']=clock
    elif kind=='ad':
        if i==DINER:
            s['diner_after']=s['count']+DINER_GAP
        s['ad_at']=s['count']+rng.randint(4,8)
    elif kind!='special':
        s['due'][kind]=s['seconds']+60*rng.randint(*CADENCE[kind])
    s['last'][i]=clock
    s['aired'][i]=s['serial']
    if variant:
        s['now']=variant
        if key=='0':
            s.update(artist_skip=1,couple_left=2)
        s['last'][variant]=clock
        s['aired'][variant]=s['serial']

def register_theta(clips,folder):
    path=ROOT/'Letters/eddie.wav'
    if not path.with_suffix('.hold').exists():
        with wave.open(str(path)) as audio:
            clips['letter-eddie']=dict(kind='letter',key='0',start=0.,source=str(path),
                title='Letters from the Wasteland - A Letter for Eddie',presenter='Ruby Mercer',
                length=audio.getnframes()/audio.getframerate(),needs={})
    for part in (1,2,3):
        path=folder/(str(part)+'.wav')
        with wave.open(str(path)) as audio:
            duration=audio.getnframes()/audio.getframerate()
        clips[f'theta-{part}']=dict(kind='serial',part=part,key='1',start=0.,presenter='Kit Mercer',
            title=f'The Theta Signal - Part {part}',source=str(path),length=duration,needs={})

def theta_boundary(s,clips,clock,ctx):
    previous=clips[s['now']]
    if previous['kind']=='letter':
        s['eddie_letter_at']=clock
        s['theta_after']=max(s.get('theta_after',0),clock+24)
        return False
    if previous['kind']=='serial':
        part=previous['part']
        s['theta_next']=part%3+1
        if part==3:
            s['theta_after']=clock+7*24
        return False
    if previous['kind']!='music' or not ctx.get('_tuned') or ctx.get('_water'):
        return False
    part=s.get('theta_next',1)
    if (6<=clock%24<12 and part==1 and 'theta_resume' not in s
            and 'eddie_letter_at' not in s and not s['turn']):
        key='letter-eddie'
    elif 5<=clock%24<22 or clock<s.get('theta_after',0):
        return False
    else:
        key='theta-'+str(part)
    if key not in clips:
        return False
    s.pop('cut',None)
    s.pop('talk_start',None)
    s.update(now=key,offset=s.pop('theta_resume',0),turn=1,serial=s['serial']+1)
    return True

def advance(s,clips,clock,ctx,elapsed):
    if (clips.get(s['now'],{}).get('kind')=='serial' and
            (not ctx.get('_tuned') or (ctx.get('_clock_jump') and 5<=clock%24<22))):
        s['theta_resume']=s['offset']
        s['now']=None
    if s['now']=='letter-eddie' and not ctx.get('_tuned'):
        # An interrupted appeal can air again on a later morning music boundary.
        s['now']=None
    s['clock']=clock
    if s['now'] and clips[s['now']]['needs'] and not eligible(clips[s['now']],ctx,clock,None):
        s['now']=None
    if s['now'] is None:
        choose(s,clips,clock,ctx)
    s['seconds']+=elapsed
    s['offset']+=elapsed
    while s['offset']>=current(s,clips)['length']:
        excess=s['offset']-current(s,clips)['length']
        if not theta_boundary(s,clips,clock,ctx):
            choose(s,clips,clock,ctx)
        s['offset']+=excess

def save(s,path=HISTORY):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(s,sort_keys=True,allow_nan=False))
    tmp.replace(path)

def restore(clips,path=HISTORY):
    if not path.exists():
        return initial()
    s=json.loads(path.read_text())
    s.pop('artist_listening',None)
    s.pop('talk_start',None)
    # Preserve the point in the song on the first reload after the studio edits.
    if not s.get('studio_edits') and s.get('cut')!='plain':
        for key,at,removed in [('0-velvet',14.75,.96),('ruby-live',349.88,1.44)]:
            if s.get('now')==key and s['offset']>at:
                s['offset']=max(at,s['offset']-removed)
    s['studio_edits']=True
    if not s.get('kit31') and s.get('now') in clips:
        c=clips[s['now']]
        s['offset']=min(s['offset']+c.get('lead',0),c['length']-.01)
        s['kit31']=True
    if (s.get('now')=='letter-eddie' and 'letter-eddie' not in clips) or s.get('now') in RETIRED or str(s.get('now')).startswith(('frank-','purity-')):
        s['now']=None
        s['offset']=0
        if s.get('version')==2:
            return s
    if s['version']!=2 or not 0<=s['offset']<current(s,clips)['length']:
        raise ValueError('Invalid rotation')
    return s

def context():
    try:
        data=json.loads(CONTEXT.read_text())
        if isinstance(data,dict) and all(type(data.get(k)) in (int,float) and math.isfinite(data[k])
                                          for k in ('from_hour','until_hour')):
            return data
    except (OSError,ValueError):
        pass
    return {}

def command(c,pos):
    return ['ffplay','-loglevel','error','-nodisp','-volume','45','-autoexit',
            '-ss',str(c['start']+pos),'-t',str(c['length']-pos),c.get('source',play.tracks[c['key']])]

def read_clock():
    if time.time()-play.state.stat().st_mtime>=5:
        return None
    key,h,d,r=play.state.read_text().split()
    hour,day,scale=map(float,(h,d,r))
    if key not in ('0','1','off') or not (0<=hour<=24 and 0<=day<1e7 and 0<scale<=10000):
        raise ValueError('Invalid clock')
    return key!='off',math.floor(day)*24+hour,scale

def run(preview=None):
    clips=catalogue()
    frank_radio.register(clips,ROOT/'Frank')
    import purity_radio
    water=purity_radio.News(clips,ROOT/'Purity',play.state.parent)
    listener=frank_radio.Listener(play.state.parent)
    register_theta(clips,ROOT/'ThetaSerial')
    s=restore(clips)
    # Continue the local two-part audition once. Fresh stations start at part one.
    s.setdefault('theta_next',3 if (ROOT/'ThetaReview/reviewed.wav').exists() else 1)
    player=active=previous=None
    last=written=travel_until=checked=0
    ctx={}
    seen=time.time_ns()
    print('Director ready',len(clips),'blocks',flush=True)
    try:
        while True:
            time.sleep(.15)
            now=time.monotonic()
            try:
                stamp=play.travel.stat().st_mtime_ns
                if stamp>seen:
                    seen=stamp
                    travel_until=now+120
                    ticks=0
            except FileNotFoundError:
                pass
            try:
                sample=read_clock()
            except (OSError,ValueError):
                if now-last<5:
                    continue
                sample=None
            if not sample:
                if now<travel_until and last:
                    sample=(active is not None,previous,scale)
                else:
                    if last:
                        print('Heartbeat unavailable',s['now'],'offset',round(s['offset'],2),
                              'clock',previous,'player',player.poll() if player else None,flush=True)
                        play.stop(player)
                        s.pop('artist_listening',None)
                        s.pop("talk_start",None)
                        checked=0
                        save(s)
                        player=active=previous=None
                        last=0
                    continue
            tuned,clock,scale=sample
            elapsed=now-last if last else 0
            last=now
            jumped=False
            before=s['serial']
            if previous is None:
                previous=s['clock']
            if previous is not None:
                delta=(clock-previous)*3600/scale
                if delta>6 and now<travel_until:
                    travel_until=0
                elif abs(delta)>6:
                    # Waiting or loading: select a fresh block, never invent missed airings.
                    jumped=True
                    if clips.get(s['now'],{}).get('kind')!='serial':
                        s['now']=None
                    checked=0
                elif now<travel_until and delta:
                    ticks+=1
                    if ticks>=3:
                        travel_until=0
            previous=clock
            if tuned and preview is not None:
                play.stop(player)
                player=active=None
                try:
                    import theta_preview
                    theta_preview.audition(preview,read_clock,command,play.stop)
                except Exception as error:
                    print('Theta preview skipped:',repr(error),flush=True)
                preview=None
                last=0
                continue
            if now-checked>=2 or not checked:
                ctx=context()
                ctx['_western']=artist_radio.western(play.state.parent,clock)
                checked=now
            ctx['_bruce']=bruce_hired(play.state.parent,clock)
            ctx['_clock_jump']=jumped
            ctx['_tuned']=tuned
            ctx['_frank_live']=listener.poll(s,clips,clock,player,active,tuned)
            ctx['_water']=water.poll(s,clips,clock,player,active,tuned)
            listened(s,clips,tuned,player,active)
            artist_radio.listen(s,clips,tuned,player,active)
            advance(s,clips,clock,ctx,elapsed)
            target=s['serial'] if tuned else None
            if target!=active:
                play.stop(player)
                player=None
                active=target
                retried=False
                if tuned:
                    c=current(s,clips)
                    print('On air',c['title'],round(s['offset'],2),flush=True)
                    player=subprocess.Popen(command(c,s['offset']))
            elif player and player.poll() is not None:
                if player.returncode or current(s,clips)['length']-s['offset']>1:
                    print('Audio exited early',s['now'],'offset',round(s['offset'],2),
                          'status',player.returncode,'retry',not retried,flush=True)
                    if retried:
                        raise RuntimeError('Premature audio exit after retry')
                    retried=True
                    player=subprocess.Popen(command(current(s,clips),s['offset']))
            if before!=s['serial'] or now-written>=15:
                save(s)
                written=now
    finally:
        play.stop(player)
        if s['now'] in clips:
            save(s)

if __name__=='__main__':
    signal.signal(signal.SIGTERM,lambda *_:sys.exit())
    try:
        test = ROOT / 'ThetaReview' / 'queued.wav'
        run(test if test.is_file() else None)
    except Exception as error:
        print('Director unavailable, using original player:',repr(error),flush=True)
        play.run()
