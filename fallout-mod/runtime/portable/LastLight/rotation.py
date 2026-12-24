"""Last Light rotation rules from the 207-block Night edition."""
import math
import os
import random
import artist_radio
import frank_radio

# Minutes of active broadcast between opportunities, independent of song count.
CADENCE = {'ident':(15,25),'feature':(8,16),'news':(20,35)}

# Keep the original masters and Kit overlay intact for archival playback.
RETIRED = {'0-30', '1-7', '0-12', '0-17'}  # Under Forgiving Skies, My Atomic Sweetheart, and 0-17 stock ad montage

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
