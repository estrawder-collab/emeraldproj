// Headless harness for Ashen Requiem (libmgba, no emulator window): HL_MAP=pokeemerald.map ./hl ROM SAVE SCRIPT > log
// Build: gcc -O1 tools/ashen/hl.c -lmgba -o hl (apt libmgba-dev). Screenshots go to shots/NAME.ppm (make the dir first).
// Battle/party addresses are read from pokeemerald.map ($HL_MAP); HARN is fixed (first EWRAM symbol); SB1PTR comes from the map too.
// Script lines: boot | warp G N X Y | setflag ID | clearflag ID | getflag ID | setvar ID V | getvar ID | tap KEY [N]
//   | press KEY FRAMES | face KEY (checked) | talk KEY (face + A, checked) | follow 0/1 | wait N | shot NAME | pos | walk U3,L2 | adv [N] | advw [N] (weakens foes, the lead
//   can't faint and uses NIGHT SHADE) | lead N | untilfree [N] | heal | save | give SPECIES LV | item ID [QTY] | wild SPECIES LV [1 = shiny]
//   | peek NAME N (screenshot + A, N times) | type TEXT (naming screen: starts on upper case, flips to lower after
//   the first letter, like the game; then OK) | partyhp SLOT [HP] | rec FILE.wav | recstop | vrec FILE.rgb | vrecstop (raw RGB24 frames) | frames | bgm SONG
// KEY: A B SELECT START RIGHT LEFT UP DOWN (or U D), RR = R button, LL = L button.
#include <mgba/core/core.h>
#include <mgba/internal/arm/arm.h>
#include <mgba/core/serialize.h>
#include <mgba-util/vfs.h>
#include <mgba/core/blip_buf.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <fcntl.h>
#include <stdarg.h>
#include <mgba/core/log.h>
// HL_LOG=1: print the emulator's error-level messages (invalid jumps, undefined instructions, bad memory) as "MGBA ..." lines.
static void hlLog(struct mLogger *l, int cat, enum mLogLevel lvl, const char *fmt, va_list args)
{
    (void)l;
    if (!(lvl & (mLOG_ERROR | mLOG_FATAL | mLOG_GAME_ERROR | mLOG_WARN))) return;
    printf("MGBA %s %d: ", mLogCategoryName(cat), lvl); vprintf(fmt, args); printf("\n"); fflush(stdout);
}
static struct mLogger sHlLogger = { .log = hlLog };
#define W 240
#define H 160
#define HARN 0x02000004
static uint32_t SB1PTR = 0x030051c4;   // gSaveBlock1Ptr, read from the map file too (an IWRAM variable moves it)
#define OFF_FLAGS 4956  // SaveBlock1.flags (Build 53; was 4720 before the bigger bag)
#define OFF_VARS 5256   // SaveBlock1.vars (Build 53; was 5020)
static uint32_t BMONS = 0x02000514, PARTIES = 0x0203260c, CB2 = 0x030066c4, BATTLECB2 = 0x080859b1, ACTCUR = 0x0200026c, MOVECUR = 0x02000270;
// Reads symbol addresses from pokeemerald.map (path in $HL_MAP, default ./pokeemerald.map) so a rebuild doesn't break them.
static uint32_t mapsym(const char *name, uint32_t dflt)
{
    const char *path = getenv("HL_MAP"); char line[512]; FILE *f = fopen(path ? path : "pokeemerald.map", "r");
    if (!f) return dflt;
    while (fgets(line, sizeof line, f))
    {
        unsigned long a; char n[256];
        if (sscanf(line, " 0x%lx %255s", &a, n) == 2 && !strcmp(n, name) && !strchr(line, '(')) { fclose(f); return (uint32_t)a; }
    }
    fclose(f); return dflt;
}
static uint32_t PM_LO, PM_HI;
static uint32_t PARTYIDX = 0x0200015c, AVATAR = 0x02001600, OBJS = 0x02001630;   // party_menu.o's .text: a callback2 in there is the party menu
static void mapobj(const char *obj)
{
    const char *path = getenv("HL_MAP"); char line[512]; FILE *f = fopen(path ? path : "pokeemerald.map", "r");
    if (!f) return;
    while (fgets(line, sizeof line, f))
    {
        unsigned long a, n; char o[256];
        if (sscanf(line, " .text 0x%lx 0x%lx %255s", &a, &n, o) == 3 && !strcmp(o, obj)) { PM_LO = a; PM_HI = a + n; break; }
    }
    fclose(f);
}
static struct mCore *core; static color_t fb[W * H]; static unsigned keys; static unsigned frame;
// Audio recording (rec FILE.wav / recstop): 32768 Hz stereo 16-bit, drained from the core every frame.
static FILE *recf; static unsigned recn;
static void recdrain(void)
{
    blip_t *l = core->getAudioChannel(core, 0), *r = core->getAudioChannel(core, 1);
    short buf[2048 * 2];
    int n;
    while ((n = blip_samples_avail(l)) > 0)
    {
        if (n > 2048) n = 2048;
        blip_read_samples(l, buf, n, 1);
        blip_read_samples(r, buf + 1, n, 1);
        if (recf) { fwrite(buf, 4, n, recf); recn += n; }
    }
}
static void wavhdr(FILE *f, unsigned n)
{
    unsigned rate = 32768, bytes = n * 4; unsigned short s16;
    fseek(f, 0, SEEK_SET); fwrite("RIFF", 1, 4, f); unsigned v = 36 + bytes; fwrite(&v, 4, 1, f); fwrite("WAVEfmt ", 1, 8, f);
    v = 16; fwrite(&v, 4, 1, f); s16 = 1; fwrite(&s16, 2, 1, f); s16 = 2; fwrite(&s16, 2, 1, f); fwrite(&rate, 4, 1, f);
    v = rate * 4; fwrite(&v, 4, 1, f); s16 = 4; fwrite(&s16, 2, 1, f); s16 = 16; fwrite(&s16, 2, 1, f); fwrite("data", 1, 4, f); fwrite(&bytes, 4, 1, f);
}
// Video recording (vrec FILE.rgb / vrecstop): every frame as raw RGB24 240x160 (ffmpeg -f rawvideo -pix_fmt rgb24 -s 240x160 -r 59.7275)
static FILE *vrecf; static unsigned vrecn;
static void vrecframe(void)
{
    static unsigned char row[W * H * 3];
    for (int i = 0; i < W * H; i++) { uint32_t c = fb[i]; row[i * 3] = c & 0xFF; row[i * 3 + 1] = (c >> 8) & 0xFF; row[i * 3 + 2] = (c >> 16) & 0xFF; }
    fwrite(row, 1, sizeof row, vrecf); vrecn++;
}
static void run(int n) { while (n-- > 0) { core->setKeys(core, keys); core->runFrame(core); frame++; recdrain(); if (vrecf) vrecframe(); } }
static void tap(unsigned k, int hold, int after) { keys = k; run(hold); keys = 0; run(after); }
static uint32_t r32(uint32_t a) { return core->busRead32(core, a); }
static unsigned r16(uint32_t a) { return core->busRead16(core, a); }
static unsigned r8(uint32_t a) { return core->busRead8(core, a); }
static void w8(uint32_t a, unsigned v) { core->busWrite8(core, a, v); }
static void w16(uint32_t a, unsigned v) { core->busWrite16(core, a, v); }
static unsigned key1(const char *s)
{
    const char *n[] = {"A", "B", "SELECT", "START", "RIGHT", "LEFT", "UP", "DOWN", "R", "L"};
    const char *n2[] = {"A", "B", "SELECT", "START", "R", "L", "U", "D", "RR", "LL"};
    for (int i = 0; i < 10; i++) if (!strcasecmp(s, n[i]) || !strcmp(s, n2[i])) return 1u << i;
    return 0;
}
static unsigned key(const char *s)   // "B+RIGHT" presses both
{
    char buf[64]; unsigned k = 0; char *t, *save = NULL;
    snprintf(buf, sizeof buf, "%s", s);
    for (t = strtok_r(buf, "+", &save); t; t = strtok_r(NULL, "+", &save)) k |= key1(t);
    return k;
}
static void shot(const char *name)
{
    char p[256]; snprintf(p, sizeof p, "shots/%s.ppm", name);
    FILE *f = fopen(p, "wb"); fprintf(f, "P6 %d %d 255\n", W, H);
    for (int i = 0; i < W * H; i++) { uint32_t c = fb[i]; fputc(c & 0xFF, f); fputc((c >> 8) & 0xFF, f); fputc((c >> 16) & 0xFF, f); }
    fclose(f);
}
static int flag(int id) { return (r8(r32(SB1PTR) + OFF_FLAGS + id / 8) >> (id % 8)) & 1; }
static void setflag(int id, int on)
{
    uint32_t a = r32(SB1PTR) + OFF_FLAGS + id / 8; unsigned v = r8(a);
    w8(a, on ? (v | (1u << (id % 8))) : (v & ~(1u << (id % 8))));
}
static void pos(int *x, int *y) { uint32_t b = r32(SB1PTR); *x = (int16_t)r16(b); *y = (int16_t)r16(b + 2); }
static int inbattle(void) { return r32(CB2) == BATTLECB2; }
static int hfree(void) { return r8(HARN + 19) == 1; }
// the player's facing direction (1 S, 2 N, 3 W, 4 E) and the d-pad bit for each
static int facing(void) { return r8(OBJS + r8(AVATAR + 5) * 0x24 + 0x18) & 15; }
static unsigned dirkey(int d) { return d == 1 ? 1u << 7 : d == 2 ? 1u << 6 : d == 3 ? 1u << 5 : 1u << 4; }
static int keydir(unsigned k) { return k == 1u << 7 ? 1 : k == 1u << 6 ? 2 : k == 1u << 5 ? 3 : k == 1u << 4 ? 4 : 0; }
// turn in place and check it took (a 2-frame tap is sometimes eaten after a warp or a text box)
static int face(unsigned k)
{
    int d = keydir(k);
    for (int i = 0; i < 6 && d; i++)
    {
        if (facing() == d) return 1;
        keys = k; run(2); keys = 0; run(14);
    }
    return d && facing() == d;
}
// first healthy party slot that isn't the one in battle (for a forced switch)
static int benchslot(void)
{
    unsigned active = r16(PARTYIDX);
    for (int i = 0; i < 6; i++)
        if (i != (int)active && r16(PARTIES + i * 100 + 86) > 0 && r32(PARTIES + i * 100) != 0) return i;
    return -1;
}
static void weaken(void)
{
    for (int t = 1; t <= 3; t += 2)
        for (int i = 0; i < 6; i++) { uint32_t a = PARTIES + t * 600 + i * 100 + 86; if (r16(a) > 1) w16(a, 1); }
    for (int bt = 1; bt <= 3; bt += 2) { uint32_t a = BMONS + bt * 140 + 42; if (r16(a) > 1) w16(a, 1); }
    for (int bt = 0; bt <= 2; bt += 2)
    {
        uint32_t m = BMONS + bt * 140; unsigned hp = r16(m + 42), mx = r16(m + 46);
        if (hp > 0) { w16(m + 42, 999); w16(m + 46, 999); }   // our side can't be knocked out (a faint that already
                                                             // happened, e.g. Explosion / Destiny Bond, is left alone)
        unsigned ml = r8(m + 136); if ((ml & 127) > 1) w8(m + 136, (ml & 128) | 1);
    }
    // lead's move 1 = NIGHT SHADE, move 2 = SEISMIC TOSS: between them they hit every type (Night Shade misses
    // Normal types, Seismic Toss misses Ghosts), so the cursor alternates every 64 calls
    static unsigned wc; wc++;
    w16(BMONS + 12, 101); w8(BMONS + 37, 30); w16(BMONS + 14, 69); w8(BMONS + 38, 30);
    w8(ACTCUR, 0); w8(MOVECUR, (wc >> 6) & 1);
}
static void adv(int t, int w)
{
    int n = 0, stable = 0; uint32_t lastf = r32(HARN + 20);
    run(2);
    while (n < t)
    {
        int ib = inbattle();
        if (w && ib) weaken();
        uint32_t cb = r32(CB2);
        if (w && cb >= PM_LO && cb < PM_HI && (r8(CB2 - 4 + 0x439) & 2))
        {   // forced switch in battle (the lead "fainted", e.g. Destiny Bond / Perish Song): send in the first healthy
            // POKeMON on the bench. The cursor starts on slot 0; step down to that slot, open its menu, SHIFT.
            int sl = benchslot();
            tap(2, 4, 20); tap(2, 4, 20);
            for (int i = 0; i < (sl < 0 ? 1 : sl); i++) tap(0x80, 4, 12);
            tap(1, 4, 20); tap(1, 4, 30); n++; continue;
        }
        uint32_t f = r32(HARN + 20);
        if (!ib && f != lastf && hfree()) stable += 4; else stable = 0;
        lastf = f;
        if (stable >= 40) break;
        if (stable == 0) { tap(1, 4, 4); n++; } else run(4);
    }
    printf("adv %d%s\n", n, n >= t ? " TIMEOUT" : "");
}
static void mailbox(int cmd)
{
    w8(HARN + 4, cmd);
    for (int i = 0; i < 600 && r8(HARN + 4); i++) run(1);
    run(30);
}
int main(int argc, char **argv)
{
    BMONS = mapsym("gBattleMons", BMONS); PARTIES = mapsym("gParties", PARTIES); CB2 = mapsym("gMain", CB2 - 4) + 4;
    BATTLECB2 = mapsym("BattleMainCB2", BATTLECB2 - 1) | 1; ACTCUR = mapsym("gActionSelectionCursor", ACTCUR);
    MOVECUR = mapsym("gMoveSelectionCursor", MOVECUR); mapobj("src/party_menu.o");
    SB1PTR = mapsym("gSaveBlock1Ptr", SB1PTR);
    PARTYIDX = mapsym("gBattlerPartyIndexes", PARTYIDX); AVATAR = mapsym("gPlayerAvatar", AVATAR); OBJS = mapsym("gObjectEvents", OBJS);
    if (getenv("HL_LOG")) mLogSetDefaultLogger(&sHlLogger);
    core = mCoreFind(argv[1]); core->init(core); mCoreInitConfig(core, NULL);
    core->setVideoBuffer(core, fb, W); mCoreLoadFile(core, argv[1]);
    core->loadSave(core, VFileOpen(argv[2], O_RDWR)); core->reset(core);
    core->setAudioBufferSize(core, 2048);
    blip_set_rates(core->getAudioChannel(core, 0), core->frequency(core), 32768);
    blip_set_rates(core->getAudioChannel(core, 1), core->frequency(core), 32768);
    FILE *sf = fopen(argv[3], "r"); char line[512];
    while (fgets(line, sizeof line, sf))
    {
        char op[32] = "", a[128] = "", b[64] = "", c[64] = "", d[64] = "";
        if (sscanf(line, "%31s %127s %63s %63s %63s", op, a, b, c, d) < 1 || op[0] == '#') continue;
        if (!strcmp(op, "boot"))
        {
            run(400); tap(1, 4, 200); tap(1, 4, 150); tap(1, 4, 400);
            for (int i = 0; i < 20; i++) tap(1, 4, 30);
            for (int i = 0; i < 1200 && !hfree(); i++) run(1);
            core->busWrite32(core, HARN, 0x41534854);
            if (getenv("HL_NOFOLLOW")) { setflag(0x26, 1); run(30); }   // no follower POKeMON (they eat A presses)
            printf("boot free=%d\n", hfree());
        }
        else if (!strcmp(op, "warp"))
        {
            core->busWrite32(core, HARN, 0x41534854);
            w8(HARN + 5, atoi(a)); w8(HARN + 6, atoi(b)); w16(HARN + 8, atoi(c)); w16(HARN + 10, atoi(d));
            mailbox(1); run(120);
            int x, y; pos(&x, &y); uint32_t s = r32(SB1PTR); printf("warp -> %d/%d %d,%d\n", r8(s + 4), r8(s + 5), x, y);
        }
        else if (!strcmp(op, "lead"))
        {
            int n = atoi(a); uint8_t slot[100], tmp[100];
            for (int i = 0; i < 100; i++) slot[i] = r8(PARTIES + n * 100 + i);
            for (int j = n; j >= 1; j--) { for (int i = 0; i < 100; i++) tmp[i] = r8(PARTIES + (j - 1) * 100 + i); for (int i = 0; i < 100; i++) w8(PARTIES + j * 100 + i, tmp[i]); }
            for (int i = 0; i < 100; i++) w8(PARTIES + i, slot[i]);
            printf("lead %d\n", n);
        }
        else if (!strcmp(op, "untilfree")) { int st = 0, t = 0; uint32_t lf = r32(HARN + 20); while (st < 20 && t < (a[0] ? atoi(a) : 600)) { run(1); t++; uint32_t f = r32(HARN + 20); st = (hfree() && f != lf) ? st + 1 : 0; lf = f; } printf("untilfree %d\n", t); }
        else if (!strcmp(op, "lose"))   // make the player's side lose the current battle: every other party member at 0 HP, the lead at 1
        {
            for (int i = 1; i < 6; i++) { uint32_t a = PARTIES + i * 100 + 86; if (r16(a) > 0) w16(a, 0); }
            w16(BMONS + 42, 1); w16(BMONS + 2 * 140 + 42, 0); printf("lose\n");
        }
        else if (!strcmp(op, "pc"))   // where the CPU is (after a hang): pc and lr
        {
            struct ARMCore *cpu = core->cpu;
            printf("pc %08x lr %08x cpsr %08x\n", (unsigned)cpu->gprs[15], (unsigned)cpu->gprs[14], (unsigned)cpu->cpsr.packed);
        }
        else if (!strcmp(op, "mem")) { unsigned long ad = strtoul(a, NULL, 0); int n = b[0] ? atoi(b) : 1; printf("mem"); for (int i = 0; i < n; i++) printf(" %08x", r32(ad + 4 * i)); printf("\n"); }
        else if (!strcmp(op, "peek")) { int n = atoi(b); for (int i = 0; i < n; i++) { run(30); if (inbattle()) weaken(); char nm[160]; snprintf(nm, sizeof nm, "%s_%02d", a, i); shot(nm); tap(1, 4, 6); } printf("peek %s %d\n", a, n); }
        else if (!strcmp(op, "type"))   // type on the naming screen (starts on the lower-case page, cursor at 0,0), then OK
        {
            static const char *pages[3][4] = {{"abcdef .", "ghijkl ,", "mnopqrs ", "tuvwxyz "},
                                              {"01234   ", "56789   ", "!?  /-  ", "        "},
                                              {"ABCDEF .", "GHIJKL ,", "MNOPQRS ", "TUVWXYZ "}};
            int page = 2, cx = 0, cy = 0;    // page: 0 lower, 1 symbols, 2 upper (starts upper; SELECT cycles 2->0->1->2)
            for (char *ch = a; *ch; ch++)
            {
                int tp = -1, tr = 0, tc = 0;
                for (int pg = 0; pg < 3 && tp < 0; pg++)
                    for (int r = 0; r < 4 && tp < 0; r++)
                        for (int c = 0; c < 8; c++)
                            if (pages[pg][r][c] == *ch && *ch != ' ') { tp = pg; tr = r; tc = c; break; }
                if (tp < 0) { printf("type: no key for %c\n", *ch); continue; }
                if (tp != page)
                {
                    while (cx > 0) { tap(1u << 5, 4, 16); cx--; }
                    while (page != tp) { tap(1u << 2, 4, 70); page = (page + 1) % 3; }
                }
                while (cy < tr) { tap(1u << 7, 4, 16); cy++; }
                while (cy > tr) { tap(1u << 6, 4, 16); cy--; }
                while (cx < tc) { tap(1u << 4, 4, 16); cx++; }
                while (cx > tc) { tap(1u << 5, 4, 16); cx--; }
                tap(1, 4, 16);
                if (page == 2 && ch == a) { page = 0; run(30); }   // the first upper-case letter flips to lower case
            }
            run(20); shot("typed"); tap(1u << 3, 3, 20); tap(1, 3, 10);   // START (cursor to OK), A
            printf("type %s\n", a);
        }
        else if (!strcmp(op, "partyhp")) { int i = atoi(a); uint32_t ad = PARTIES + i * 100 + 86; if (b[0]) w16(ad, atoi(b)); printf("party %d hp %u/%u\n", i, r16(ad), r16(ad + 2)); }
        else if (!strcmp(op, "credits")) { mailbox(4); printf("credits\n"); }
        else if (!strcmp(op, "heal")) { mailbox(3); printf("heal\n"); }
        else if (!strcmp(op, "bgm")) { w16(HARN + 12, atoi(a)); mailbox(9); printf("bgm %s\n", a); }
        else if (!strcmp(op, "count")) { w16(HARN + 14, atoi(a)); mailbox(8); printf("count %s = %d\n", a, r8(HARN + 18)); }
        else if (!strcmp(op, "script")) { w16(HARN + 14, atoi(a)); mailbox(10); printf("script %s\n", a); }
        else if (!strcmp(op, "save")) { mailbox(7); run(60); printf("save %d\n", r8(HARN + 18)); }
        else if (!strcmp(op, "give")) { w16(HARN + 12, atoi(a)); w8(HARN + 7, atoi(b)); w16(HARN + 14, c[0] ? atoi(c) : 0); mailbox(2); printf("give %s %s %s\n", a, b, c); }   // give SPECIES LV [HELD ITEM]
        else if (!strcmp(op, "wild")) { core->busWrite32(core, HARN, 0x41534854); w16(HARN + 12, strtol(a, NULL, 0)); w8(HARN + 7, atoi(b)); w16(HARN + 14, c[0] ? atoi(c) : 0); mailbox(6); printf("wild %s %s\n", a, b); }
        else if (!strcmp(op, "item")) { w16(HARN + 14, strtol(a, NULL, 0)); w8(HARN + 7, b[0] ? atoi(b) : 1); mailbox(5); printf("item %s\n", a); }
        else if (!strcmp(op, "setflag")) { setflag(strtol(a, NULL, 0), 1); printf("setflag %s\n", a); }
        else if (!strcmp(op, "clearflag")) { setflag(strtol(a, NULL, 0), 0); printf("clearflag %s\n", a); }
        else if (!strcmp(op, "getflag")) printf("flag %s = %d\n", a, flag(strtol(a, NULL, 0)));
        else if (!strcmp(op, "setvar")) { w16(r32(SB1PTR) + OFF_VARS + (strtol(a, NULL, 0) - 0x4000) * 2, strtol(b, NULL, 0)); printf("setvar %s %s\n", a, b); }
        else if (!strcmp(op, "getvar")) printf("var %s = %u\n", a, r16(r32(SB1PTR) + OFF_VARS + (strtol(a, NULL, 0) - 0x4000) * 2));
        else if (!strcmp(op, "tap")) { int n = b[0] ? atoi(b) : 1; for (int i = 0; i < n; i++) tap(key(a), 6, 10); }
        else if (!strcmp(op, "rec")) { recdrain(); recf = fopen(a, "wb"); recn = 0; wavhdr(recf, 0); printf("rec %s\n", a); }
        else if (!strcmp(op, "recstop")) { if (recf) { wavhdr(recf, recn); fclose(recf); recf = NULL; printf("recstop %u samples\n", recn); } }
        else if (!strcmp(op, "poke")) { w8(strtoul(a, NULL, 0), strtoul(b, NULL, 0)); printf("poke %s %s\n", a, b); }
        else if (!strcmp(op, "vrec")) { if (vrecf) fclose(vrecf); vrecf = fopen(a, "wb"); vrecn = 0; printf("vrec %s\n", a); }
        else if (!strcmp(op, "vrecstop")) { if (vrecf) { fclose(vrecf); vrecf = NULL; printf("vrecstop %u frames\n", vrecn); } }
        else if (!strcmp(op, "frames")) { printf("frame %u\n", frame); }
        else if (!strcmp(op, "press")) { keys = key(a); run(atoi(b)); keys = 0; run(1); }
        else if (!strcmp(op, "hold")) { keys = key(a); run(atoi(b)); }   // like press, but the key stays down (bike runs); "hold - N" lets go
        else if (!strcmp(op, "face")) { int ok = face(key(a)); printf("face %s %s\n", a, ok ? "ok" : "FAILED"); }
        else if (!strcmp(op, "talk"))   // talk DIR: face DIR, press A, check a script started (retries; reports)
        {
            unsigned k = key(a); int ok = 0;
            for (int i = 0; i < 4 && !ok; i++)
            {
                face(k); tap(1, 4, 2);
                for (int t = 0; t < 40 && !ok; t++) { run(1); ok = !hfree() || inbattle(); }
            }
            printf("talk %s %s\n", a, ok ? "ok" : "NOTHING");
        }
        else if (!strcmp(op, "follow"))   // follow 0 hides the follower POKeMON (FLAG_FOLLOWERS_OFF), follow 1 brings it back
        {
            setflag(0x26, !atoi(a)); run(30); printf("follow %s\n", a);
        }
        else if (!strcmp(op, "wait")) run(atoi(a));
        else if (!strcmp(op, "film")) { char nm[64]; keys = key(a); for (int i = 0; i < atoi(b); i++) { run(1); snprintf(nm, sizeof nm, "%s%03d", c, i); shot(nm); } keys = 0; run(1); }
        else if (!strcmp(op, "shot")) { shot(a); printf("shot %s\n", a); }
        else if (!strcmp(op, "pos")) { int x, y; pos(&x, &y); uint32_t s = r32(SB1PTR); printf("pos %d/%d %d,%d free=%d battle=%d\n", r8(s + 4), r8(s + 5), x, y, hfree(), inbattle()); }
        else if (!strcmp(op, "adv")) adv(b[0] ? atoi(b) : (a[0] ? atoi(a) : 200), 0);
        else if (!strcmp(op, "advw")) adv(a[0] ? atoi(a) : 400, 1);
        else if (!strcmp(op, "walk"))
        {
            for (char *seg = strtok(a, ","); seg; seg = strtok(NULL, ","))
            {
                if (seg[0] == 'F' && seg[1]) { char fk[2] = {seg[1], 0}; if (!face(key(fk))) printf("walk: face %s failed\n", fk); continue; }
                char dk[2] = {seg[0], 0}; int n = seg[1] ? atoi(seg + 1) : 1; unsigned k = key(dk);
                for (int i = 0; i < n; i++)
                {
                    int x0, y0, x, y, t = 0; pos(&x0, &y0);
                    keys = k;
                    do { run(1); pos(&x, &y); t++; } while (x == x0 && y == y0 && t < 40);
                    keys = 0; run(8);
                    if (x == x0 && y == y0) { printf("walk blocked at %d,%d (%s)\n", x, y, seg); goto walkdone; }
                    if (!hfree()) { int t2 = 0; while (!hfree() && t2 < 90) { run(1); t2++; } if (!hfree()) { printf("walk interrupted at %d,%d\n", x, y); goto walkdone; } }
                }
            }
            walkdone:;
            int x, y; pos(&x, &y); printf("walk -> %d,%d\n", x, y);
        }
        else printf("unknown %s\n", op);
        fflush(stdout);
    }
    core->deinit(core);   // writes the save data back to the .sav file
    return 0;
}
