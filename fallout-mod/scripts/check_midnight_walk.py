"""Read the local catalogue and exercise scheduling in memory. No game control."""
from collections import Counter
import director as d
import purity_radio

clips = d.catalogue()
d.frank_radio.register(clips, d.ROOT / 'Frank')
purity_radio.News(clips, d.ROOT / 'Purity', d.play.state.parent)
d.register_theta(clips, d.ROOT / 'ThetaSerial')
missing = [i for i, c in clips.items()
           if not d.Path(c.get('source', d.play.tracks[c['key']])).is_file()]
assert not missing, missing
print(len(clips), Counter(c['kind'] for c in clips.values()))
songs = {i: c for i, c in clips.items() if c['kind'] == 'music'
         and 'artist' not in c and i not in ('0-marsh', '1-marsh')}
print('Song titles', len({c['title'] for c in songs.values()}),
      'shift slots', Counter(c['key'] for c in songs.values()))
counts = Counter()
for run in range(100):
    state = dict(d.initial(), seed=f'walk-{run}')
    ctx = {'_tuned': True}
    played = []
    seen = set()
    elapsed = 0
    while elapsed < 1800:
        clock = 14.5 + elapsed / 120
        d.advance(state, clips, clock, ctx, 0)
        clip = d.current(state, clips)
        key = state['now']
        title = clips[key]['title']
        if title in seen:
            counts['repeated title events'] += 1
        seen.add(title)
        played.append((int(elapsed), key, title))
        if clock >= 24:
            counts['after midnight starts'] += 1
        if key.startswith('theta-'):
            counts[key] += 1
        left = clip['length'] - state['offset']
        assert left > 0
        elapsed += left
        if elapsed >= 1800:
            break
        d.advance(state, clips, 14.5 + elapsed / 120, ctx, left + .00001)
    if run == 0:
        for row in played:
            print(*row)
print(counts)
