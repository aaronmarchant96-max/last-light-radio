// Integration fixture. Start in an isolated game directory, never a real install.
#include <windows.h>
#include <stdio.h>
#include <stdbool.h>
#include <string.h>
typedef struct { DWORD version, runtime, editor, isEditor; } Host;
typedef struct { DWORD version; const char *name; DWORD build; } Info;
static void tick(const char *key, int hour, int count) {
    for (int i=0;i<count;i++) {
        FILE *f=fopen("LastLightPortableState.txt","w");
        if (!f) ExitProcess(6);
        fprintf(f,"%s %d 21 30",key,hour);
        fclose(f);
        Sleep(500);
    }
}
int main(void) {
    if (GetFileAttributesA("FalloutNV.exe")!=INVALID_FILE_ATTRIBUTES ||
        GetFileAttributesA("fixture-only")==INVALID_FILE_ATTRIBUTES) return 7;
    HMODULE dll=LoadLibraryW(L"Data\\NVSE\\Plugins\\LastLight.dll");
    if (!dll) return 1;
    bool (*query)(Host*,Info*)=(void*)GetProcAddress(dll,"NVSEPlugin_Query");
    bool (*load)(Host*)=(void*)GetProcAddress(dll,"NVSEPlugin_Load");
    Host host={0,0,0,1};
    Info info={0};
    if (!query || !load || query(&host,&info) || load(&host)) return 2;
    host.isEditor=0;
    if (!query(&host,&info) || strcmp(info.name,"Last Light Radio")) return 3;
    if (!load(&host)) return 4;
    tick("off",12,5);
    tick("0",12,10);
    tick("off",12,3);
    tick("1",1,8);
    puts("Host exited normally");
    return 0;
}
