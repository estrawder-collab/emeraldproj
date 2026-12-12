// Headless harness for Ashen Requiem (libmgba, no emulator window): hl ROM SAVE SCRIPT > log
// Build: gcc -O1 tools/ashen/hl.c -lmgba -o hl (apt libmgba-dev). Screenshots go to shots/NAME.ppm (make the dir first).
// The RAM addresses below are for the current build: refresh them from pokeemerald.map (same symbols as ashen_test.lua).
// Extra commands: lead N, untilfree [N], heal, item ID [QTY], peek NAME N (screenshot + A, N times; weakens foes in battle).
// advw keeps the test lead alive (999 HP) and makes its first move NIGHT SHADE.
// Script lines: boot | warp G N X Y | setflag ID | clearflag ID | setvar ID V | getflag ID | getvar ID | tap KEY [N]
//   | press KEY FRAMES | wait N | shot NAME | pos | walk U3,L2 | adv [N] | advw [N] | face KEY | savestate | loadstate
#include <mgba/core/core.h>
#include <mgba/core/serialize.h>
#include <mgba-util/vfs.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <fcntl.h>
#define W 240
#define H 160
#define HARN 0x02000004
#define SB1PTR 0x030051c4
#define OFF_FLAGS 4720
#define OFF_VARS 5020
#define BMONS 0x02000514
#define PARTIES 0x0203260c
#define CB2 0x030066c4
#define BATTLECB2 0x080859b1
static struct mCore *core; static color_t fb[W * H]; static unsigned keys; static unsigned frame;
static void run(int n) { while (n-- > 0) { core->setKeys(core, keys); core->runFrame(core); frame++; } }
static void tap(unsigned k, int hold, int after) { keys = k; run(hold); keys = 0; run(after); }
static uint32_t r32(uint32_t a) { return core->busRead32(core, a); }
static unsigned r16(uint32_t a) { return core->busRead16(core, a); }
static unsigned r8(uint32_t a) { return core->busRead8(core, a); }
static void w8(uint32_t a, unsigned v) { core->busWrite8(core, a, v); }
static void w16(uint32_t a, unsigned v) { core->busWrite16(core, a, v); }
static unsigned key(const char *s)
{
    const char *n[] = {"A", "B", "SELECT", "START", "RIGHT", "LEFT", "UP", "DOWN", "R", "L"};
    const char *n2[] = {"A", "B", "SELECT", "START", "R", "L", "U", "D", "RR", "LL"};
    for (int i = 0; i < 10; i++) if (!strcasecmp(s, n[i]) || !strcmp(s, n2[i])) return 1u << i;
    return 0;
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
static void weaken(void)
{
    for (int t = 1; t <= 3; t += 2)
        for (int i = 0; i < 6; i++) { uint32_t a = PARTIES + t * 600 + i * 100 + 86; if (r16(a) > 1) w16(a, 1); }
    for (int bt = 1; bt <= 3; bt += 2) { uint32_t a = BMONS + bt * 140 + 42; if (r16(a) > 1) w16(a, 1); }
    for (int bt = 0; bt <= 2; bt += 2)
    {
        uint32_t m = BMONS + bt * 140; unsigned hp = r16(m + 42), mx = r16(m + 46);
        if (bt == 0 || hp > 0) { w16(m + 42, 999); w16(m + 46, 999); }   // the test lead can't be knocked out
        unsigned ml = r8(m + 136); if ((ml & 127) > 1) w8(m + 136, (ml & 128) | 1);
    }
    w16(BMONS + 12, 101); w8(BMONS + 37, 30);   // lead's move 1 = NIGHT SHADE (hits everything we fight here)
    w8(0x0200026c, 0); w8(0x02000270, 0);
}
static void adv(int t, int w)
{
    int n = 0, stable = 0; uint32_t lastf = r32(HARN + 20);
    run(2);
    while (n < t)
    {
        int ib = inbattle();
        if (w && ib) weaken();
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
    core = mCoreFind(argv[1]); core->init(core); mCoreInitConfig(core, NULL);
    core->setVideoBuffer(core, fb, W); mCoreLoadFile(core, argv[1]);
    core->loadSave(core, VFileOpen(argv[2], O_RDWR)); core->reset(core);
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
        else if (!strcmp(op, "peek")) { int n = atoi(b); for (int i = 0; i < n; i++) { run(30); if (inbattle()) weaken(); char nm[160]; snprintf(nm, sizeof nm, "%s_%02d", a, i); shot(nm); tap(1, 4, 6); } printf("peek %s %d\n", a, n); }
        else if (!strcmp(op, "heal")) { mailbox(3); printf("heal\n"); }
        else if (!strcmp(op, "item")) { w16(HARN + 14, strtol(a, NULL, 0)); w8(HARN + 7, b[0] ? atoi(b) : 1); mailbox(5); printf("item %s\n", a); }
        else if (!strcmp(op, "setflag")) { setflag(strtol(a, NULL, 0), 1); printf("setflag %s\n", a); }
        else if (!strcmp(op, "clearflag")) { setflag(strtol(a, NULL, 0), 0); printf("clearflag %s\n", a); }
        else if (!strcmp(op, "getflag")) printf("flag %s = %d\n", a, flag(strtol(a, NULL, 0)));
        else if (!strcmp(op, "setvar")) { w16(r32(SB1PTR) + OFF_VARS + (strtol(a, NULL, 0) - 0x4000) * 2, strtol(b, NULL, 0)); printf("setvar %s %s\n", a, b); }
        else if (!strcmp(op, "getvar")) printf("var %s = %u\n", a, r16(r32(SB1PTR) + OFF_VARS + (strtol(a, NULL, 0) - 0x4000) * 2));
        else if (!strcmp(op, "tap")) { int n = b[0] ? atoi(b) : 1; for (int i = 0; i < n; i++) tap(key(a), 6, 10); }
        else if (!strcmp(op, "press")) { keys = key(a); run(atoi(b)); keys = 0; run(1); }
        else if (!strcmp(op, "face")) { tap(key(a), 2, 12); }
        else if (!strcmp(op, "wait")) run(atoi(a));
        else if (!strcmp(op, "shot")) { shot(a); printf("shot %s\n", a); }
        else if (!strcmp(op, "pos")) { int x, y; pos(&x, &y); uint32_t s = r32(SB1PTR); printf("pos %d/%d %d,%d free=%d battle=%d\n", r8(s + 4), r8(s + 5), x, y, hfree(), inbattle()); }
        else if (!strcmp(op, "adv")) adv(b[0] ? atoi(b) : (a[0] ? atoi(a) : 200), 0);
        else if (!strcmp(op, "advw")) adv(a[0] ? atoi(a) : 400, 1);
        else if (!strcmp(op, "walk"))
        {
            for (char *seg = strtok(a, ","); seg; seg = strtok(NULL, ","))
            {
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
    return 0;
}
