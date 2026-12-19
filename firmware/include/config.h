// config.h - tunable settings shared by every board. Board pins live in include/boards/.
#pragma once

// ---- Drive geometry -------------------------------------------------------------------
// DRIVE_OMNI (reference robot, 4 omni wheels at 45 deg) or DRIVE_MECANUM.
#if !defined(DRIVE_OMNI) && !defined(DRIVE_MECANUM)
#define DRIVE_OMNI
#endif

// How strongly a full spin command (w = 1) is mixed into the wheels compared with a
// full translation command. 1.0 is a good start for the reference geometry.
#ifndef SPIN_WEIGHT
#define SPIN_WEIGHT 1.0f
#endif

// Overall speed limit (0..1). Start low on a new build, raise it after the safety tests.
#ifndef SPEED_LIMIT
#define SPEED_LIMIT 0.6f
#endif

// ---- Safety ---------------------------------------------------------------------------
// Motors stop when no valid command has arrived for this long (the host must keep sending).
#ifndef COMMAND_TIMEOUT_MS
#define COMMAND_TIMEOUT_MS 300
#endif
// A legacy single-letter command keeps moving for this long.
#ifndef LEGACY_HOLD_MS
#define LEGACY_HOLD_MS 250
#endif
// Kicker: pulse length used by "$K" without argument / the legacy "X", the hard maximum,
// and the minimum time between two kicks (lets the solenoid and the supply recover).
#ifndef KICK_DEFAULT_MS
#define KICK_DEFAULT_MS 30
#endif
#ifndef KICK_MAX_MS
#define KICK_MAX_MS 60
#endif
#ifndef KICK_COOLDOWN_MS
#define KICK_COOLDOWN_MS 700
#endif
// Battery cut-off (volts). 3S Li-ion: 9.6 V = 3.2 V per cell. Set to 0 to disable.
#ifndef BATTERY_CUTOFF_V
#define BATTERY_CUTOFF_V 9.6f
#endif

// ---- Serial ---------------------------------------------------------------------------
#ifndef HOST_BAUD
#define HOST_BAUD 115200
#endif
