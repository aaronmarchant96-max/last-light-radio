// The first four fields and the two public entry points follow xNVSE PluginAPI.h.
// No hooks, game memory offsets, scripts, or save records.
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <stdbool.h>
#include <stdio.h>
#include <wchar.h>

typedef struct { DWORD version, runtime, editor, isEditor; } Host;
typedef struct { DWORD version; const char *name; DWORD build; } Info;

__declspec(dllexport) bool NVSEPlugin_Query(const Host *host, Info *info) {
    if (!host || !info) return false;
    info->version=1;
    info->name="Last Light Radio";
    info->build=1;
    return !host->isEditor;
}

__declspec(dllexport) bool NVSEPlugin_Load(const Host *host) {
    if (!host || host->isEditor) return false;
    wchar_t game[1024], root[1200], exe[1300], script[1300], cmd[4200];
    DWORD size=GetModuleFileNameW(NULL,game,1024);
    if (!size || size>=1024) return false;
    wchar_t *sep=wcsrchr(game,L'\\');
    if (!sep) return false;
    *sep=0;
    swprintf(root,1200,L"%ls\\Data\\LastLight",game);
    swprintf(exe,1300,L"%ls\\pythonw.exe",root);
    swprintf(script,1300,L"%ls\\station.py",root);
    if (GetFileAttributesW(exe)==INVALID_FILE_ATTRIBUTES ||
        GetFileAttributesW(script)==INVALID_FILE_ATTRIBUTES) return false;
    swprintf(cmd,4200,L"\"%ls\" -I -B \"%ls\" --game \"%ls\" --parent %lu",
             exe,script,game,GetCurrentProcessId());
    STARTUPINFOW startup={0};
    PROCESS_INFORMATION proc={0};
    startup.cb=sizeof(startup);
    if (!CreateProcessW(exe,cmd,NULL,NULL,FALSE,CREATE_NO_WINDOW,NULL,game,&startup,&proc))
        return false;
    CloseHandle(proc.hThread);
    CloseHandle(proc.hProcess);
    return true;
}
