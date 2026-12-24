# My Atomic Sweetheart

The station skips this song and its introduction. Original recordings remain intact.

The director drops 0-12 before building alternate presentations. A saved position inside that track clears on restore. See [the change](../../fallout-mod/scripts/retire-sweetheart.patch).

On December 17 the user service last-light-radio restarted with 174 blocks and played Frank Doyle - A Good Time. TTW stayed open. Run python3 -B RadioDominion/LastLight/test_director.py from Games/TTW to check rotation and restore. Backups are in Games/tmp/llr-aqua-pura/sweetheart.

The suite passed after simulating the selected cut duration for each play. Playback timing code is unchanged.

Installed SHA256

    9fd0b402ef9a6af1ac301774177410fe9e2cf3c8ad79ff03a6a236b713c0fb6a  director.py
    33369e12517898013a8d527d5b51542aae08a5f32cd8d47b53bd856ff7503235  test_director.py
