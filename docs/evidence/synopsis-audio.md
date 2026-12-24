# What is in the radio library

The private player has roughly four hours and ten minutes of stored sound. Some recordings are alternate versions of the same material. Familiar Fallout music is included in the development catalogue.

## Counting the recordings

On December 22, 2026, the Mercer Landing startup log reported 203 blocks. The installed Last Light - Portable Alpha/LastLight/station.json has 203 clip entries and 189 bank files. The music entries group into 35 distinct title strings. Ruby's solo performance is stored as a special. A file, scheduled entry and song are different counts. The measured duration is 249.95 minutes across files, including variants. This is neither a unique music duration nor a promise about public distribution.

## Reproduce

In the installed LastLight directory with Mutagen available, run the following in Python.

    import json, collections, pathlib, mutagen
    d = json.loads(pathlib.Path('station.json').read_text())
    c = list(d['clips'].values())
    print(len(c), len(d['files']), collections.Counter(x['kind'] for x in c))
    print(len({x['title'] for x in c if x['kind']=='music'}))
    print(sum(mutagen.File(str(p)).info.length for p in pathlib.Path('bank').iterdir())/60)

The split was 108 conversation and caller entries, 65 music entries, 10 features, 7 station IDs, 4 ads, 3 news entries, 3 serial installments, 2 water reports and 1 special. See [station startup](mercer-radio.md), [Margaret mix](dec18-songs.md), [broadcast guide](../../radio/PROGRAMMING.md), [proposed band](../../radio/travelling-musicians.md), [quest drafts](../../fallout-mod/quests/README.md) and [installed yard changes](yard-drainage.md).
