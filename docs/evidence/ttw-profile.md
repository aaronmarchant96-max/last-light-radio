# Continue from the current character

Steam now opens the profile with the Canterbury Commons autosave and the matching script data. The other profile keeps its separate save list.

The Steam 22380 Proton redirector passes --profile TTW-LastLight-Test run -e "New Vegas" to Mod Organizer. The previous launcher and verified full saves directory are in Games/TTW/backups/lastlight-restore-1797574995. To verify, compare the command line in mo2/logs/mo_interface.log and selected_profile in mo2/ModOrganizer.ini. The launcher can be reverted by restoring the saved proton script alone.

## December 18 launch checks

    c6beee1dee5a07be7205030f0335995c66055f3205b38da7607750888156be37  backups/lastlight-restore-1797574995/saves/autosave.fos
    dc36a5f3faaf67beecf322cd0b785c5716453a83714b79bcfda49a4e14373d60  backups/lastlight-restore-1797574995/saves/autosave.nvse
    fbd2c2dd005fba7662bfef83a346f64c66fbe88c43a58e1581eaa2c8dcbe00a8  backups/lastlight-restore-1797574995/proton
    27a82c393d2c26f726815af04100a9a807b8bebc0c30318d2bdb27fc0628dfeb  /home/aaron/.var/app/com.valvesoftware.Steam/.local/share/Steam/compatibilitytools.d/mo2_22380_proton_redirector/proton

## December 20 launch

Steam 22380 opened the Fallout New Vegas window. The Mod Organizer command at 06:30:09 UTC selected TTW-LastLight-Test. The Last Light service was active with 203 blocks. All five [letters and interview masters](theta-interview.md#ruby-and-kit) matched the recorded hashes. No save was selected by the agent. In-game listening remains unverified.

## December 20 freeze

The station started Part 3 at 00:54:00 local system time. The game heartbeat stopped at 00:54:18. The session error log contained 3210 PortaShelter01Script entries. These observations do not establish a cause. Games/TTW/backups/freeze-20261220-005504 contains the logs, rotation, previous audio and the 00:50 Capital Wasteland autosave with matching script data. Both save files compared equal to the originals after stopping Fallout.

    467cd3716514e3bbe4d0c3bacd5fde82665a968660365700c67eb8c625b44bb0  autosave.fos
    30a5198d167cfe739abb46e0792b7953d3145030c5cb672cc95389792881c647  autosave.nvse

The Steam relaunch started Mod Organizer with TTW-LastLight-Test at 06:56:35 UTC. The Fallout window opened and the radio service was active. No save was selected by the agent.
