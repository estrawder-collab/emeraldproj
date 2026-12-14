// Ashen Requiem: THE PHOTO SAFARI (round 22; tools/ashen/gen_safari.py writes the scripts and src/data/ashen_safari.h).
// INES lends you the PRESS CAMERA; using it (bag or SELECT) photographs the wild POKeMON you face, or failing that the
// nearest one on screen. Twelve species are on her list; she pays for each new photo and, with all twelve, gives a prize.
// VAR_ASHEN_SAFARI: bits 0-11 photographed, 12 camera given, 13 done. VAR_ASHEN_SAFARI_PAID: bits 0-11 paid.
// No EWRAM data.
#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "pokedex.h"
#include "pokemon.h"
#include "string_util.h"
#include "constants/event_objects.h"
#include "constants/species.h"
#include "constants/vars.h"

struct AshenSafariEntry { u16 species; const u8 *where; };
#include "data/ashen_safari.h"

// the OWE the camera points at: in front of the player within 5 tiles, else the nearest within 6
static struct ObjectEvent *CameraTarget(void)
{
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    s16 px = player->currentCoords.x, py = player->currentCoords.y;
    s16 fx = 0, fy = 0;
    u32 i, best = 0xFFFF, bestFront = 0xFFFF;
    struct ObjectEvent *near = NULL, *front = NULL;
    switch (player->facingDirection)
    {
    case DIR_NORTH: fy = -1; break;
    case DIR_SOUTH: fy = 1; break;
    case DIR_WEST:  fx = -1; break;
    default:        fx = 1; break;
    }
    for (i = 0; i < OBJECT_EVENTS_COUNT; i++)
    {
        struct ObjectEvent *o = &gObjectEvents[i];
        s16 dx, dy;
        u32 d;
        if (!o->active || o->invisible || o->isPlayer || o->localId == OBJ_EVENT_ID_FOLLOWER)
            continue;
        if (!(o->graphicsId & OBJ_EVENT_MON))
            continue;
        dx = o->currentCoords.x - px;
        dy = o->currentCoords.y - py;
        d = (dx < 0 ? -dx : dx) + (dy < 0 ? -dy : dy);
        if (d <= 6 && d < best)
        {
            best = d;
            near = o;
        }
        // in front: along the facing line, within a one-tile-wide band
        if ((fx != 0 && dx * fx > 0 && dx * fx <= 5 && dy >= -1 && dy <= 1)
         || (fy != 0 && dy * fy > 0 && dy * fy <= 5 && dx >= -1 && dx <= 1))
        {
            if (d < bestFront)
            {
                bestFront = d;
                front = o;
            }
        }
    }
    return front != NULL ? front : near;
}

// special: VAR_RESULT 0 nothing to photograph, 1 a new photo for the list, 2 not on the list, 3 already have it.
// STR_VAR_1 = the species.
void AshenCameraSnap(void)
{
    struct ObjectEvent *o = CameraTarget();
    u32 species, i, v;
    if (o == NULL)
    {
        gSpecialVar_Result = 0;
        return;
    }
    species = OW_SPECIES(o);
    StringCopy(gStringVar1, GetSpeciesName(species));
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(species), FLAG_SET_SEEN);
    for (i = 0; i < ARRAY_COUNT(sAshenSafari); i++)
        if (sAshenSafari[i].species == species)
            break;
    if (i == ARRAY_COUNT(sAshenSafari) || !(VarGet(VAR_ASHEN_SAFARI) & (1 << 12)))
    {
        gSpecialVar_Result = 2;
        return;
    }
    v = VarGet(VAR_ASHEN_SAFARI);
    if (v & (1 << i))
    {
        gSpecialVar_Result = 3;
        return;
    }
    VarSet(VAR_ASHEN_SAFARI, v | (1 << i));
    gSpecialVar_Result = 1;
}

// special: the first photo not yet paid for. VAR_RESULT = its index (marked paid), or 0xFF if none; STR_VAR_1 = species
void AshenSafariNextUnpaid(void)
{
    u32 have = VarGet(VAR_ASHEN_SAFARI), paid = VarGet(VAR_ASHEN_SAFARI_PAID), i;
    for (i = 0; i < ARRAY_COUNT(sAshenSafari); i++)
    {
        if ((have & (1 << i)) && !(paid & (1 << i)))
        {
            VarSet(VAR_ASHEN_SAFARI_PAID, paid | (1 << i));
            StringCopy(gStringVar1, GetSpeciesName(sAshenSafari[i].species));
            gSpecialVar_Result = i;
            return;
        }
    }
    gSpecialVar_Result = 0xFF;
}

// special: VAR_RESULT = photos taken; STR_VAR_1 / STR_VAR_2 = the first species still missing and where it lives
void AshenSafariCount(void)
{
    u32 have = VarGet(VAR_ASHEN_SAFARI), i, n = 0, first = 0xFF;
    for (i = 0; i < ARRAY_COUNT(sAshenSafari); i++)
    {
        if (have & (1 << i))
            n++;
        else if (first == 0xFF)
            first = i;
    }
    gSpecialVar_Result = n;
    if (first != 0xFF)
    {
        StringCopy(gStringVar1, GetSpeciesName(sAshenSafari[first].species));
        StringCopy(gStringVar2, sAshenSafari[first].where);
    }
}
