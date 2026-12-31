# Claude Office Workers

[![Build](https://github.com/bsoverns/ClaudeOfficeWorkers/actions/workflows/build.yml/badge.svg)](https://github.com/bsoverns/ClaudeOfficeWorkers/actions/workflows/build.yml)
[![Latest release](https://img.shields.io/github/v/release/bsoverns/ClaudeOfficeWorkers?label=download)](https://github.com/bsoverns/ClaudeOfficeWorkers/releases/latest)

An animated office that shows what Claude Code is doing, so you notice when it's done. Cursor can
have an [office of its own](#cursor-office), running as a separate process. If you only want the numbers, the
[Usage Widget](#usage-widget) is a small separate window with your Claude tokens and cost and your Cursor spend.

Cursor is now Grok Build. The name changed on 2026-11-30. The Cursor office stays. Grok Build also has its own
office, the [Grok Build office](#grok-build-office). It is a third, separate process.

![The office in the Hero HQ theme: heroes and villains on break, eight jobs at their stations, one in the Hero Med Bay and one waiting in the mailroom](docs/images/hero-hq.png)

## Download

There's a separate office for each tool, plus a small cost widget. Get the ones you use. Every change merged
to `main` builds a new release automatically; see
[all releases and their notes](https://github.com/bsoverns/ClaudeOfficeWorkers/releases).
`VERSION.txt` in the folder says which build you have.

> The Windows exes aren't code-signed, so SmartScreen may warn the first time. Click
> **More info → Run anyway**, or right-click the zip → **Properties** → tick **Unblock** before unzipping.

### For Claude Code

**[⬇ Download ClaudeOffice.zip (latest)](https://github.com/bsoverns/ClaudeOfficeWorkers/releases/latest/download/ClaudeOffice.zip)**

For 64-bit Windows, with no Python needed. Unzip it somewhere it can stay, double-click
**Connect Claude Code.bat** once (then restart open Claude Code sessions), and open
**ClaudeOffice.exe**.

**[⬇ Download ClaudeOffice-mac.zip (latest)](https://github.com/bsoverns/ClaudeOfficeWorkers/releases/latest/download/ClaudeOffice-mac.zip)**

For macOS 11 or newer. It runs on the Mac's own Python 3.9 or newer (if `python3` is missing, run
`xcode-select --install` once). Unzip it somewhere it can stay, e.g. `/Applications/ClaudeOffice-mac`, then:

1. The app isn't signed, so clear the download flag once in Terminal:
   `xattr -dr com.apple.quarantine /Applications/ClaudeOffice-mac` (use your folder's path).
2. Double-click **Connect Claude Code.command** (then restart open Claude Code sessions).
3. Open **ClaudeOffice.app**. It uses Chrome, Edge, Brave, Chromium or Vivaldi for its own
   window, or your default browser if none of those is installed.

### For Cursor

**[⬇ Download CursorOffice.zip (latest)](https://github.com/bsoverns/ClaudeOfficeWorkers/releases/latest/download/CursorOffice.zip)**

For 64-bit Windows, with no Python needed. Unzip it somewhere it can stay, double-click
**Connect Cursor.bat** once (restart Cursor if nothing shows up), and open **CursorOffice.exe**.
See [Cursor office](#cursor-office) for how it differs from the Claude one and how to show your Cursor cost.

**[⬇ Download CursorOffice-mac.zip (latest)](https://github.com/bsoverns/ClaudeOfficeWorkers/releases/latest/download/CursorOffice-mac.zip)**

For macOS 11 or newer. It runs on the Mac's own Python 3.9 or newer (if `python3` is missing, run
`xcode-select --install` once). Unzip it somewhere it can stay, e.g. `/Applications/CursorOffice-mac`, then:

1. The app isn't signed, so clear the download flag once in Terminal:
   `xattr -dr com.apple.quarantine /Applications/CursorOffice-mac` (use your folder's path).
2. Double-click **Connect Cursor.command** (restart Cursor if nothing shows up).
3. Open **CursorOffice.app**. It uses Chrome, Edge, Brave, Chromium or Vivaldi for its own
   window, or your default browser if none of those is installed.

### For Grok Build

**[⬇ Download GrokOffice.zip (latest)](https://github.com/bsoverns/ClaudeOfficeWorkers/releases/latest/download/GrokOffice.zip)**

For 64-bit Windows. You do not need Python. Unzip it to a folder that stays. Double-click
**Connect Grok Build.bat** one time. If the office shows nothing, restart Grok Build. Open **GrokOffice.exe**.
See [Grok Build office](#grok-build-office) for the differences from the other offices.

**[⬇ Download GrokOffice-mac.zip (latest)](https://github.com/bsoverns/ClaudeOfficeWorkers/releases/latest/download/GrokOffice-mac.zip)**

For macOS 11 or newer. It uses the Mac's own Python 3.9 or newer. If `python3` is missing, run
`xcode-select --install` one time. Unzip it to a folder that stays, for example `/Applications/GrokOffice-mac`. Then:

1. The app is not signed. Clear the download flag one time in Terminal:
   `xattr -dr com.apple.quarantine /Applications/GrokOffice-mac` (use the path of your folder).
2. Double-click **Connect Grok Build.command**. If the office shows nothing, restart Grok Build.
3. Open **GrokOffice.app**.

### Just the costs: Usage Widget

**[⬇ Download UsageWidget.zip (latest)](https://github.com/bsoverns/ClaudeOfficeWorkers/releases/latest/download/UsageWidget.zip)**

For 64-bit Windows, with no Python needed. A small always-on-top window with today's Claude tokens and cost and your
Cursor spend. It needs no setup and neither office: unzip it and open **UsageWidget.exe**. See [Usage Widget](#usage-widget).

**[⬇ Download UsageWidget-mac.zip (latest)](https://github.com/bsoverns/ClaudeOfficeWorkers/releases/latest/download/UsageWidget-mac.zip)**

For macOS 11 or newer. It runs on a Python 3.9 or newer on your Mac that has `tkinter`: the one from [python.org](https://www.python.org/downloads/) does, and with Homebrew run
`brew install python-tk`. Unzip it somewhere it can stay, e.g. `/Applications/UsageWidget-mac`, then:

1. The app isn't signed, so clear the download flag once in Terminal:
   `xattr -dr com.apple.quarantine /Applications/UsageWidget-mac` (use your folder's path).
2. Open **UsageWidget.app**.

### What you get

Sixteen workers hang out in the break room (TV, couch, pool, ping pong, kitchen, vending
machine, arcade, a nap room with cots, smoking patio with a cat). When you give Claude a task, the
boss (Claude, at the big desk) pages a worker over the PA; they walk to the boss for a work
slip and head to a station: carpentry, blacksmith, dairy barn, beekeeper, bakery, greenhouse, pizzeria,
art studio, valet parking, chem lab, server room or shipping. Everyone gets a turn before
anyone goes twice, and a session keeps the same worker and station for every task it
gives (as long as they're free). Each subagent gets its own random character, kept for the whole
session: an agent named in its description ("Neo: fix three bugs") or by the Agent tool's `name`
comes back as the same character every time (its slip reads "Tasha as Neo"), and a continued agent
keeps its character. Those links are saved with the office and freed when the session ends (done,
**Done ✓**, `/clear`, `/exit`, 12 hours). When Claude starts subagents, the session's worker becomes
team lead: they run a meeting (each lead takes their own chair at the table, chats with other
leads and now and then watches a training video on the whiteboard), page each helper to the meeting room, hand
them their slips there, and supervise until the helpers are done (a lead whose turn ends while
helpers are still out keeps waiting for them in the meeting; it only waits on you once the last
one is back). A failed tool sends the worker to the Troubleshooting desk (staffed by a
rubber duck); when Claude stops or needs permission, the worker waits in the mailroom,
a chime plays and the tab shows a red icon. Say "done" and they go back on break. The work slip
shows the session's name as the Claude app shows it (your rename, else the app's own title),
or your first prompt until the session has a name. In every theme but Dev Shop, a worker heading
to a station shows that station's mission instead, as its sign reads ("Slay the Dragon"); the
session's name stays in the side panel and the tooltip. Slips sit where they don't cover the worker,
the station they work at or the room's signs, boards, TV and doorways (with a thin line back to
the worker when they aren't right overhead), never overlap each other or a speech bubble, and
shrink to a one-line name tag in a crowded room. Once a worker reaches their station (every theme),
the slip shrinks to that name tag too; hover or click them for the full slip. Speech bubbles stay within three lines (five in
Hero HQ and Might & Mayhem) and show Claude's Markdown (tables, code, bold) as plain text.

On break, people chat with whoever is nearby: short back-and-forth exchanges about fish in the
microwave, last night's game, the stock market, reply-all disasters, TPS reports and the
cover-sheet memo, being asked to come in on Saturday (and Sunday), and more. The break room's big
wall TV (with the couch and rug lined up under it; the vending machine and arcade stand by the
pool table, the dining table by the kitchen) flips channels every 40 seconds through 21 shows
(the match, a paternity-test talk show, a survey game show, a soap opera, then parodies: a
cloud-bill pricing game, small-claims court, a screaming chef, a briefcase game full of stack traces, a nature documentary, the shopping
channel, an infomercial, a flowchart-painting show, a true-crime series about the stapler, a
legacy-code appraisal, a tabs-vs-spaces cage match, the news, the weather, a renovation show,
slow-motion golf, a dating show for servers, and American Chopbot, a family robot shop with
confessional interviews, chairs through windows and a six-week build that only tells the time),
and the couch comments on each and reacts to the big moments; on American Chopbot each theme has
some lines of its own (the Sci-Fi crew fears an uprising, Might & Mayhem calls it a golem). You have the remote:
the two buttons under the TV's bottom-right corner change the channel (red goes back, green goes forward),
the new show starts from the top with its channel number on screen for a moment, and the 40-second
rotation carries on from there. Everyone walks around the furniture:
paths go around tables, counters and station equipment, and only step onto a couch, beanbag or
chair to sit on it.

Everything is drawn in code (no images or libraries) and runs on your own PC: prompts and
tool activity go only to the local server on `127.0.0.1`, never anywhere else. (The only internet use is the
[optional Cursor cost check](#cursor-office) in the Cursor office and the [Usage Widget](#usage-widget), and only if you turn it on.
The Grok Build office never uses the internet.)

## Cost and privacy

> **The office costs no tokens and adds nothing to your Claude usage.** It only listens: it
> never calls Claude or any other AI model, and Claude never sees anything it does.

| | What happens | Why it's free |
|---|---|---|
| 🎣 **Hooks** | Claude Code runs a small script for each event (prompt sent, tool used, stop, subagent start and end). | They're `command` hooks, the kind that just runs a program. Claude Code's `prompt` and `agent` hook types ask the model and cost tokens; the office uses neither. |
| 🤫 **Hook output** | The script prints nothing and always exits 0, even on errors. | For some events (like `UserPromptSubmit`) Claude Code adds a hook's output to Claude's context. No output means nothing is added. |
| ⚡ **Speed** | Every hook is `async` with a 5-second limit, and the post gives up after half a second. | Claude never waits on the office. If it isn't running, the post fails instantly and nothing happens. |
| 🏠 **Network** | The script posts the event to `http://127.0.0.1:<port>/api/hook`, your own PC. | No internet, no API keys, no telemetry, no update checks. The page loads no CDNs, fonts or images. |
| 📄 **Your files** | The script reads the end of the session's transcript (on disk) to find its name, and a subagent's small `.meta.json` for its task description. For the [token meter](#token-meter), the server reads every transcript changed today when it opens, then the new lines of each session's transcripts as it reports in. | Plain local file reads. Prompts and messages are trimmed to 2,000 characters and tool results are dropped before the post. The token meter keeps only token counts per model. |

What it does cost is a moment of CPU: each hook starts a short-lived Python process (or
`ClaudeOffice.exe --hook`). The office remembers its jobs in a local state file (see
[Settings](#settings-right-hand-panel)); nothing leaves your machine. To check for yourself, read
[src/claude_hook.py](src/claude_hook.py) (about 120 lines) and the hook list in
[src/install_hooks.py](src/install_hooks.py).

## Themes

Pick one on the clock-in screen; your pick becomes the default (change it under Settings). With no
pick yet the office opens in Might & Mayhem.

- **Classic Office** (hidden): carpentry, blacksmith, dairy barn, beekeeper, bakery, greenhouse,
  pizzeria, art studio, valet parking, chem lab, server room, shipping. It is no longer in the
  Theme menu or on the clock-in screen, but it stays in the code as the base every theme maps onto:
  its 12 station slots (`STA`, `STATION_ORDER`) are what the other themes re-skin. A saved Classic
  pick opens Might & Mayhem instead. (In the browser console, `setTheme('classic')` still shows it.)
- **Game Studio** (game development): a small video game studio. The staff are streamers in gaming headsets, pixel
  artists in berets, VR testers in goggles and a motion-capture crew in dotted suits (nobody's turban or hijab gets
  a beret or a VR strap). Stations are the Design Wall, Game Engine, Gameplay Code (a runner that really jumps its crates),
  Bug Hunt, 3D Modeling (a vase that flips between solid and wireframe), Level Editor (tiles fill in as they work),
  Sound Studio, Pixel Art (the canvas paints itself a pixel at a time), the Boss Fight against SCOPE CREEP, the
  Playtest Lab, the Render Farm and Release Day. A pixel sunset out the window, a slime chasing a coin over the patio;
  the boss wears a headset, and the break room talk turns to release dates and fishing. All its sprites (`GSP` in
  `index.html`) are original.
- **Sci-Fi Station**: the staff become astronauts, aliens (including xenomorph-style ones), robots, cyborgs and space wizards with laser
  swords; stations are Mission Control, Orbital Cloud, Wormhole, Hull Breach, Data Core,
  Launch Pad, Engine Room, Xeno Lab, Alien Nest, Simulation Deck, Robot Bay and Cargo Bay.
  The boss wears a space helmet and a UFO drifts over the patio.
- **Haunted House**: Dracula, Frankenstein, the Wolfman, mummies, witches, skeletons, ghosts,
  zombies, slime monsters, demons and pumpkin-head scarecrows; stations are the Ticket Crypt, Storm Tower, Branching Woods, Cursed Junk, Witch's
  Cauldron, Gravedigging, Mad Lab, Snake Pit, the Dungeon, Potion Testing, Igor's Workshop and
  Coffin Shipping. Jack-o'-lanterns, cobwebs, fog and bats; the boss wears a witch's hat.
- **Neon City** (cyberpunk): netrunners with VR visors and data cables, street samurai with
  neon katanas, LED-mask punks whose masks cycle pixel faces, glitching holo-idols, corpo suits
  with AR monocles and briefcases, ripperdocs with chrome hands, drone couriers (a drone follows
  them) and androids with glowing seams. Stations are the Gig Board, Data Tower, Fork Alley,
  Ripperdoc Clinic, Data Vault, Drop Zone, Mod Garage, Snake Arcade, the Blackwall, Sim Dojo,
  Chop Shop and Surveillance. Rain, neon signs, a skyline window, a hover car; the boss wears
  an AR visor.
- **North Pole** (Christmas): elves with jingle-bell hats, Santa and Mrs. Claus, reindeer (one with
  a glowing red nose), gingerbread people, snowmen and ugly-sweater wearers (nobody's turban or
  hijab gets a hat or antlers). Stations are the Nice List, Sleigh Hangar, Tree Farm, Toy Repair,
  Cookie Kitchen, Chimney Drop, Snow Machine, Letters to Santa, the Yeti Cave, Toy Testing,
  Lights & Wiring and Gift Wrapping. Falling snow, string lights, stockings, a wreath, trees with
  presents in the boss's office and the break room corner, a snowman on the patio and Santa's sleigh across the moon; the boss wears
  a Santa hat, and the break room talk turns to Secret Santa and eggnog.
- **Pirate Cove**: pirates with bandanas, eyepatches and gold earrings, deckhands in striped
  shirts, buccaneers in tricorns, pirates with a parrot on the shoulder, a bearded captain and a
  few cursed skeleton pirates (nobody's turban or hijab gets a hat or bandana). Stations are the
  Treasure Map, Hoist the Sails, Bottle Post, Hull Patching, the Galley, the Cannon Deck, the
  Ship's Wheel, Parrot Review ("PEP 8! PEP 8!"), the Kraken, Walk the Plank, the Bilge Pump and
  the Cargo Hold. Jolly Roger bunting, a ship sailing past the window, and the patio becomes a
  beach with a palm tree and a treasure chest; the boss wears a captain's tricorn, and the break
  room talk turns to grog and buried treasure.
- **Stone Age**: cave people in spotted fur tunics with bones in their hair, hunters with fang
  necklaces and face paint, shamans in triceratops-skull caps, and coworkers in dinosaur and woolly
  mammoth onesies (nobody's turban or hijab gets a hood or skull cap). Real dinosaurs do the heavy
  lifting. Stations are the Stone Tablets, Pterodactyl Airlift, the Fossil Dig, Fire Support, the
  Stone Table, the Catapult, the Wheel (reinvented again), Cave Paintings, the T-Rex Den, Volcano
  Testing, Dino Power and Dino Express. A smoking volcano out the window, and the patio becomes a
  jungle with a dino egg nest; the boss wears a bone crown, and the break room talk turns to
  mammoth for lunch and who invented the wheel this time.
- **Hero HQ** (superheroes): eight heroes and eight villains (even roster ids are heroes, odd ones
  villains), each with a suit, cape, emblem and mask in their power's colors; villains wear a
  horned cowl (nobody's turban or hijab gets one). The chest emblem shows the power; the back of
  the cape shows the side, so you can tell them apart from behind: heroes have three white
  stripes, villains an all-seeing eye in a black triangle (`capeSign()`; on a wheelchair it sits
  on the cape hem below the seat, since the backrest hides the rest). Powers, one each: super strength, heat, flight,
  cold, telepathy, electricity, teleportation, psychokinesis, super speed, time, regeneration,
  shapeshifting, telekinesis, portals, invisibility with force fields and eye rays (`POWERS` in `index.html`; hover
  a worker to see their alias and power). Most of the break is the usual break-room stuff, but a
  hero and a villain who end up chatting usually trade corny superhero insults, and about a third
  of their chats end in a short duel on the spot: fire, ice, lightning, eye beams, portals, a time
  stop, a shapeshifter turning into their rival, fliers floating overhead. Heroes never fight
  heroes and villains never fight villains. When either one is paged the duel ends on the spot
  and they head to work. Powers also get them around: the teleporter and the portal maker
  blink to the end of long trips, the speedster runs 2.5x with afterimages, fliers glide along
  their path at 2x without a walking animation and the invisible one fades out while walking.
  Veil (invisibility) can also throw up a force-field bubble: in a duel it stops about half the
  attacks aimed at her (never while she's frozen, so she can still be hit). Fire, ice, lightning, eye
  rays, mind blasts, shock waves, lifts and time stops bounce off it back onto the attacker, and punches
  and rushes leave the attacker seeing stars; teleports, portals and shapeshifting slip through. Her
  own turn is either a sneaky invisible bonk or a force push.
  The quieter powers show off on break too, every minute or so per person and only while they're
  idle (it stops the moment they're paged or walk off): Bulwark (strength) walks over and lifts the
  couch or the dining table overhead when nobody is using it, then sets it back down exactly where it
  was (its seats are off limits while it's up); Mend (regeneration)
  pops an arm off, cartoon style, and grows it back; Paradox (time) makes people walking nearby
  walk backwards along the way they came for a moment; Mindwave (telepathy) mind-links someone
  nearby and reads their mind or plants a thought (the patio cat moment is still there); Rupture
  (psychokinesis) sends a ripple across the floor that makes everyone nearby hop; and Facade
  (shapeshifting) borrows a coworker's face for a few seconds (hover him: the tooltip still says
  who he really is); and Veil puts a force-field bubble over herself or someone idle nearby for a
  few seconds (whoever is inside doesn't hop when Rupture shakes the floor). When the ping pong table
  is free, Dash (super speed) plays against herself, racing around the front of the table after every
  hit, and Blink (teleportation) does too, blinking from one end to the other in a puff; nobody else
  can sit down at the table until the game is over. To see one right away, run `heroTry(w, true)` in the browser console with a
  worker from `workers`.
  The break-room furniture takes a beating too, but only a piece nobody is using: heat and eye rays
  set the couch, dining table, pool table, ping pong table, vending machine, arcade or patio bench
  on fire, cold freezes it solid (icicles and all), electricity leaves it crackling for a few
  seconds, Bulwark lifts any of them but the bench, Levity floats one in a glowing aura from where
  she stands, Rupture's quake rattles one nearby and Paradox stops one in a golden time-stop glow.
  Nobody sits at a piece while something is happening to it. Fire and ice stay until someone fixes
  them (45 seconds at most): whoever on break has the cold power puts out a fire ("Chill out."),
  heat or eye rays melt the ice ("Ice to meet you."), and otherwise the nearest hero takes the
  fire extinguisher or the de-icer flamethrower off the wall below the break-room clock, sprays it
  and hangs it back up. Paged on the way, they drop it (it's back on its hook) and the next hero
  takes over. The patio cat hisses and bolts when its bench is hit, waits beside it until it's
  safe, then strolls back. Facade sometimes plays a prank instead of borrowing a face: he poofs
  into a copy of the patio cat ("MEOW!"); the real one hisses and runs laps around the patio
  until he changes back, then returns to its bench thinking "Just you wait!". If Mindwave is out
  there she hears what it thinks of him. For testing: `heroObj(w, 'couch', 'fire', true)` (pieces
  are the keys of `OBJS`; effects fire, ice, zap, lift, float, rattle, time), `heroFix(w, 'couch')`
  and `heroCatPrank(w, true)`. Stations are the Gadget Lab, Suit
  Forge, Portal Gate, Hero Hotline, Data Vault, Bio Lab, Danger Room, Comic Press, Cape
  Cleaners, Containment, Hero Supercomputer and Evidence Locker. A night skyline with a
  searchlight out the window and star bunting on the walls; the boss wears a domino mask.
- **Might & Mayhem** (fantasy): the office is an adventurers' guild, the stations are quests and work
  is done by parties. See [Might & Mayhem parties](#might--mayhem-parties) below.
- **Dev Shop**: the same floor re-skinned as where dev work happens. Three extra characters live
  only here and never take work (the "Dev Shop cast" in `index.html`):
  - **Gary**, the office manager in glasses and a pink pinstripe shirt, wanders the office with his coffee, talks about his
    Porsche and complains that someone parked in his spot.
  - **The two Bobs**, consultants with glasses and clipboards (the taller one with hair wears suspenders,
    the shorter bald one a charcoal suit jacket), always walk side by side.
    While anyone has a job, they shadow that worker and make mostly unflattering notes, following them
    to the help desk and the mailroom too; with several jobs they move on to the next worker about
    every 25 seconds. When that worker's job slip is in the way of their speech bubble, the bubble
    sits just under their feet. When the office is quiet, they grade whoever is on break: one minute
    late, leaving before six. They pick one worker per page load to adore and keep telling Gary about,
    which ends with them interviewing Gary until he slips away. Every 3 to 5 minutes they interview
    a nervous worker at the break room dining table. Nobody else sits there until they're done, and
    a new job ends the interview at once.
  - Workers out of the Bobs' earshot swap nervous chats about them.

Every theme also re-skins the three rooms that used to stay a plain office, with the same furniture
footprints so nobody walks differently. Troubleshooting room / meeting room / mailroom:

| Theme | Troubleshooting | Meeting room | Mailroom |
|---|---|---|---|
| Classic Office | help desk | whiteboard and table | pigeonholes |
| Dev Shop | on-call war room, red alert lamps, incident graph | stand-up with a kanban board and sticky notes | merge queue of PR envelopes and a CI light |
| Game Studio | debug room with a "CONTINUE?" countdown and a duck in a headset | jam room with a board-game prototype whose pawns take turns, gaming chairs and hi-scores | save point: shelves of floppy disks and a floating crystal |
| Sci-Fi Station | repair bay with a sparking panel and a force field | bridge with a holo planet | cargo teleporter pad and pods |
| Haunted House | seance desk with a crystal ball and candles | candlelit banquet table | raven post with wax-sealed letters and a coffin crate |
| Neon City | hacker den with neon terminals | holo-conference with a pulsing neon table | drone drop-off pad with glowing parcels |
| North Pole | toy repair workbench | "Naughty or Nice" list table | letters to Santa and sacks of mail |
| Pirate Cove | ship's surgeon corner with bottles | captain's chart table with a treasure map | bottle post with a parrot |
| Stone Age | shaman's cave fire | stone circle round a flat rock table | carved tablets and a pterodactyl perch |
| Hero HQ | med bay with a heartbeat monitor and triage desk | team-up room with a hologram table and a truce scoreboard | distress signals and a signal lamp |
| Might & Mayhem | Temple of Resurrection: stained glass, an altar counter, "NOW RESURRECTING: 41" | War Table: a campaign map with minis, "NEXT CAMPAIGN SESSION: TBD." | the Crossroads: a quest board, crossing roads, a "WHICH WAY?" signpost and, while someone waits on you, a "THE PARTY AWAITS YOUR COMMAND" banner |

The boss's office isn't re-skinned (a theme's `rooms` only cover these three). In Might & Mayhem it is
labelled GUILDMASTER'S KEEP (the theme's `labels`) and decorated: the boss wears a Guildmaster's crown
and a castle sits out the window. Instead of paging, the Guildmaster summons each adventurer by raising
a curved Viking horn and blowing it ("📯 Haruto, to the Keep!"): a short blast, then a long one. The
horn's sound has its own checkbox in Settings; with it off, the usual soft page blip plays. Other themes
page as before.

The rubber duck stays in every theme, usually in a matching hat (a wizard hat in Might & Mayhem).

### Might & Mayhem parties

Only this theme does any of this; every other theme sends one worker per task, with no dice and no
Dungeon Master.

- **The cast** (`FCAST` in `index.html`, costumes in `fanLook()`): everyone keeps their name, skin
  tone and mobility aid (the wheelchair and crutch users keep them in costume); race shows as ears,
  horns, tusks, scales, tails and size, class as armor, robes and weapons. No helm, hat or horns go
  over a turban or hijab, so Raj (Minotaur) shows his snout, nose ring and tail and Fatima (Demonkin)
  her glowing eyes and tail.

  | Worker | Race and class | Alignment | Role |
  |---|---|---|---|
  | Marcus | Human Knight | LG | front line |
  | Jake | Gnome Paladin (rides a corgi) | LG | front line |
  | Wei | Dwarf Cleric | NG | healer |
  | Raj | Minotaur Monk | NG | front line |
  | Haruto | Half-Orc Bard | CG | specialist |
  | Tasha | Wood Elf Ranger | CG | specialist |
  | Emily | Dragonkin Sorcerer | CG | magic |
  | Priya | High Elf Wizard | LN | magic |
  | Rosa | Catfolk Druid | TN | healer |
  | Arjun | Satyr Artificer | TN | specialist |
  | Maria | Halfling Barbarian | CN | front line |
  | Sam | Ogre Warrior | CN | front line |
  | Jamal | Lizardfolk Rogue | CN | specialist |
  | Mei | Dark Elf Warlock | LE | magic |
  | Fatima | Demonkin Necromancer | NE | magic |
  | Kenji | Goblin Alchemist | CE | specialist |

  The sidebar shows each name with an alignment badge, blue for Lawful Good through red for Chaotic
  Evil (`AL_COLOR`).
- **A task starts**: a d20 and a d6 roll in the middle of the office. The worker the server assigned
  (assignment and the API are unchanged) leads; the d6 sets the party size, 1-3 = 4 and 4-6 = 5,
  leader included. Companions are idle workers in the Tavern: a front-liner, a healer and a magic
  user first (unless the leader is one), then anyone. If the Tavern runs short, Hirelings (generic
  NPCs with a spear, never in the roster, sidebar or Tavern; at most 8 at once) fill the party; they
  wait out in the hall by the Tavern door and join the march from there.
  Companions gather inside the Tavern door; the leader gets the slip from the boss as usual, picks
  them up at the door and they walk to the quest together, leader first, at the slowest member's
  pace. Companions are only visual: the task is the leader's.
- **The quest** (12 quests on the same slots, in order: Slay the Dragon, Defeat the Evil Wizard,
  Rescue the Captive, Retrieve the Lost Artifact, Clear the Goblin Caves, Lift the Curse, Escort the
  Caravan, Slay the Lich, Tame the Hydra, Answer the Sphinx, Storm the Bandit Fort, Escape the
  Labyrinth): arrival (they look around), then the battle loop while the task runs (attacks, spells,
  arrows, songs, heals, the monster hits back), then on completion the victory (the monster falls or
  the goal is reached, the chest opens, a QUEST COMPLETE banner), and the whole party walks back to
  the Tavern. Party spots are a fixed grid of 10 on free floor inside the quest room, left of the
  scenery (`QUEST_GRID`): room for two parties at one quest. A third party there takes free floor
  cells nearby (`questOverflow`), and anyone who still doesn't fit goes back to the Tavern. A task that
  ends while the party is still on the way: they arrive, claim the win, then walk home.
- **Waiting on you / a failed tool**: the leader goes alone to the Crossroads or the Temple as usual
  (the chime still plays); the party holds the quest room until the leader is back.
- **Called away**: if a companion gets a task, they leave their party ("Called away to another
  quest!") and that party carries on smaller. Helpers (subagents, team-lead helpers) stay one worker
  each, with no dice and no party.
- **The Dungeon Master**: a small figure in red robes, hood, long beard and staff, never in the roster.
  On about 4 in 10 quests he appears in a puff of smoke once the party arrives and reads a riddle
  from a scroll (`RIDDLES`, 3 per quest). Lawful members write it down, Good ones thank him and are
  confused, Chaotic ones charge in, Evil ones ask how much for a straight answer, True Neutral
  shrugs. During the battle they grumble about it; on victory the reveal plays, then a "why didn't
  he just say it" line (from a Lawful member when there is one). Without him, normal victory chatter.
- **Chatter**: opposite alignments argue (Lawful vs Chaotic, Good vs Evil), matching ones agree, and
  everyone has signature lines; victory loot lines follow alignment (Lawful Good donates it, Chaotic
  Neutral pockets something first, Lawful Evil hands out invoices, Chaotic Evil fakes a mimic).
- **The Tavern** (the break room): a bar on the kitchen counter, ale barrels on the wall right of
  the TV, the dining table as the dice table, candles and a hanging sign; nothing new on the floor,
  so the TV, couch, rug, signs and walkways are untouched. Lawful folk sit properly at the table,
  Chaotic folk sit on it, Evil folk like the dark corner (the nap room), and Kenji is usually at the bar.
- **Sidebar**: "On the job" reads "On quest" and each card gets a party line, quest name then
  members, leader first (Hirelings left out); "Break room" reads "Tavern"; recently finished reads
  "Tasha's party completed the quest ..." (a helper with no party, or a finish from before a page reload: "Tasha completed the quest ...").
  The dice and parties for several tasks that arrive in one update are rolled after all of them have
  their workers, so nobody is drafted and then called away at once.
- **Switching themes**: leaving Might & Mayhem mid-quest sends the companions back to the break room
  (Hirelings vanish); coming back gives the running tasks parties again, with no dice.
- **Testing** (URL parameters, not in the UI): `?dm=always` or `?dm=never` forces the Dungeon
  Master on or off, `?party=4` or `?party=5` forces the party size, e.g.
  `http://127.0.0.1:8790/?dm=always&party=5`.

The orange cat on the patio bench stays too, and has opinions. When nobody is sitting on its bench it now
and then thinks out loud in a thought bubble (puffy box, trail of little circles): lasagna, fish in the
microwave, world domination if only it had thumbs. The smokers and the stretcher don't count as company:
with the whole roster on break the patio is almost never empty, so only the bench matters. Sometimes,
right after the bench empties: "I thought they'd never leave." People in other themes never notice. In
Hero HQ the telepath (whoever has the `telepathy` power in `POWERS`, Maria) can hear it. When she is on
break on the patio with someone else out there (a hero if there is one, else whoever is smoking with her),
the two have a short chat about the talking cat (checked every 6 to 12 seconds, then at most once every
2.5 to 4 minutes; it has its own timer, so other chats can't crowd it out), and now and then the cat
answers with a smug thought. When she is out there while the cat thinks, she often mutters about it.
Lines: `CAT_THOUGHTS`, `CAT_TALKS` and `CAT_SOLO` in `index.html`.

Workers spread around the office: in every theme a new task goes to a station nobody is at (a random
one, so the layout changes from run to run). Only when every station is taken do two share, at the one
with the fewest workers (the second stands beside the first; in Might & Mayhem, in the quest's party spots). A worker keeps their
station until the task is done; the next task (even the same session coming back, with the same worker)
starts at a different station unless that one is the only one with room, so people rotate instead of
camping. When someone leaves, nobody else moves; the freed station is free for the next task. A worker in the
mail room, troubleshooting room or meeting room keeps their station for when they come back. The picking lives in
`_pick_station()` in `server.py`. The server still guesses the kind of work (`AREA_RULES`, the `area`
field and `--area` in `office.py`), but it no longer decides the station.

## Run from source

Requirements: Windows 10/11, Python 3.9+ (`py`), and Edge or Chrome. No packages to install.

```
git clone https://github.com/bsoverns/ClaudeOfficeWorkers.git
cd ClaudeOfficeWorkers
git config core.hooksPath .githooks
py src\install_hooks.py
scripts\start.bat
```

`git config core.hooksPath .githooks` turns on a guard that refuses pushes to `main`
(changes go through pull requests) and one that strips Claude Code session links from commit
messages (CI also fails a PR that has one); skip it if you won't change the code.

`src\install_hooks.py` connects Claude Code once for every project. Restart open Claude Code
sessions afterwards. For a PC without Python, build the standalone app (below) and copy the zip.

On a Mac (Python 3.9+ as `python3`): `python3 src/install_hooks.py`, then `python3 src/server.py`
and open http://127.0.0.1:8777/.

## Run it

Double-click `scripts\start.bat` (or `py src\server.py`), then open http://127.0.0.1:8777/ and click
**Clock in** once so the browser allows sound. Standard-library Python only; it listens on
127.0.0.1 only. Port: `py src\server.py 9000` or env `CLAUDE_OFFICE_PORT` (set the same
variable for Claude Code so the hook follows).

Tip: open it as its own window on a second screen, e.g. `msedge --app=http://127.0.0.1:8777/`.

## Standalone app (no Python on the target PC)

`scripts\build.bat` builds `dist\ClaudeOffice\ClaudeOffice.exe` and `dist\ClaudeOffice.zip`, and
`dist\CursorOffice\CursorOffice.exe` and `dist\CursorOffice.zip` for the [Cursor office](#cursor-office) with its own cube icon
(`scripts\build.bat cursor` builds only that one), `dist\GrokOffice\GrokOffice.exe` and `dist\GrokOffice.zip` for the
[Grok Build office](#grok-build-office) (`scripts\build.bat grok` builds only that one), and `dist\UsageWidget\UsageWidget.exe` and `dist\UsageWidget.zip` for the [Usage Widget](#usage-widget)
(`scripts\build.bat widget` builds only that one). It installs PyInstaller, needed only on the PC that builds. `build/` and `dist/` are
git-ignored; rebuild rather than committing them.

A build on `main` also copies the widget to `..\@ActiveInProduction\UsageWidget` beside the repo, if `@ActiveInProduction` exists, closing and restarting that copy if it's running
(`scripts\copy_widget.ps1`). A build on any other branch leaves it alone. The offices aren't copied; they're deployed by hand.

### Mac app

`scripts/build_mac.sh` builds `dist/ClaudeOffice-mac/ClaudeOffice.app` and
`dist/ClaudeOffice-mac.zip`, and the same for `CursorOffice` (launcher `package/mac/CursorOffice`), `GrokOffice` (launcher `package/mac/GrokOffice`) and the [Usage Widget](#usage-widget) (`package/mac/UsageWidget`, which also looks for a Python with `tkinter`). There's no PyInstaller: the app is a small bash launcher
(`package/mac/ClaudeOffice`) that finds `python3` (Homebrew first, then the system one) and runs
`src/app.py`, which ships inside the app with `index.html`. It runs on any machine with `python3`
and `zip`. `VERSION=2026.10.20.1 scripts/build_mac.sh` stamps a version. The app takes the same
arguments as the exe:

```
ClaudeOffice.app/Contents/MacOS/ClaudeOffice [--server [port] | --install [--project DIR] [--uninstall] | --hook | cmd <args>]
```

The hooks run `python3 .../ClaudeOffice.app/Contents/Resources/ClaudeOffice/claude_hook.py`, using
the stable `python3` path the launcher found (passed in `CLAUDE_OFFICE_PYTHON`), so a Homebrew
Python upgrade doesn't break them. Installing from source on a Mac (`python3 src/install_hooks.py`)
writes the same stable `python3` path when it is the Python you ran it with. Saved jobs and the window profile live in
`~/Library/Application Support/ClaudeOffice`. The app is unsigned, so Gatekeeper blocks it until
the quarantine flag is cleared (see Download).

### CI and releases

`.github/workflows/build.yml` runs on every pull request: it compiles the Python, builds the
exes with the same steps as `scripts\build.bat`, and smoke-tests them (starts the built server, sends one
Claude hook event through `ClaudeOffice.exe --hook`, and checks the job arrives with the right
work area; `GrokOffice` gets one desktop app event and one terminal app event; `UsageWidget` just has to start). A macOS job runs `scripts/build_mac.sh` and the same smoke tests through the apps'
launchers. The two builds run in parallel and neither waits for the other; all their zips are
attached to the run as artifacts. When a change is merged to `main`:

1. A first job stamps the version as `YYYY.M.D.<run number>`, for example `2026.10.19.7` (written to `VERSION.txt`).
2. Once both builds pass, a release job creates a GitHub Release tagged `v<version>` with `ClaudeOffice.zip`,
   `ClaudeOffice-mac.zip`, `CursorOffice.zip`, `CursorOffice-mac.zip`, `GrokOffice.zip`, `GrokOffice-mac.zip`, `UsageWidget.zip` and `UsageWidget-mac.zip` attached; the release notes are generated from the pull requests merged
   since the last release, so give PRs clear titles.

`.github/workflows/auto-assign.yml` assigns every new PR to the repository owner.

The exe is everything in one:

```
ClaudeOffice.exe                      open the office in its own window (Edge/Chrome app mode);
                                      quits shortly after the window is closed (minimizing,
                                      PC sleep or a sleeping tab don't shut it down; if the browser
                                      crashes instead, it keeps running and the next launch reuses it)
ClaudeOffice.exe --server [port]      server only, no window
ClaudeOffice.exe --install [--project C:\repo] [--uninstall]
ClaudeOffice.exe --hook               what Claude Code runs for each event
ClaudeOffice.exe cmd <src\office.py args> e.g. cmd demo, cmd list
```

The zip includes `Connect Claude Code.bat` / `Disconnect Claude Code.bat`. Installing exe
hooks replaces Python hooks and vice versa. Rebuild after changing anything in `src/`.

`CursorOffice.exe` is the same for the Cursor office, on port 8778, and its zip has `Connect Cursor.bat`,
`Disconnect Cursor.bat` and `Check Cursor Cost.bat`:

```
CursorOffice.exe                      open the Cursor office in its own window
CursorOffice.exe --server [port]      server only, no window
CursorOffice.exe --install [--project C:\repo] [--uninstall]
CursorOffice.exe --hook               what Cursor runs for each event (the installed hooks use --cursor-hook, the same thing)
CursorOffice.exe --cost-check         what the cost screen finds on this PC (no secrets in it)
CursorOffice.exe cmd <src\office.py args> e.g. cmd demo, against this office
```

`GrokOffice.exe` is the same for the Grok Build office, on port 8780. Its zip has `Connect Grok Build.bat` and
`Disconnect Grok Build.bat`. It has no cost check. It refuses `--cost-check` and the `--cursor` arguments:

```
GrokOffice.exe                        open the Grok Build office in its own window
GrokOffice.exe --server [port]        server only, no window
GrokOffice.exe --install [--project C:\repo] [--uninstall]
GrokOffice.exe --hook desktop|tui     what Grok Build runs for each event (the installed hooks use --grok-hook, the same thing)
GrokOffice.exe cmd <src\office.py args> e.g. cmd demo, against this office
```

## Connect Claude Code

See [docs/CONNECT_A_PROJECT.md](docs/CONNECT_A_PROJECT.md): install the hooks once for every project
(`py src\install_hooks.py`) or per project with a paste-in prompt (`--project`).

## Cursor office

Cursor gets its own office: a second, separate program, `CursorOffice.exe` / `CursorOffice.app`, with its own port, jobs, window and icon, so the two
tools never mix. Run either one or both.

| | Claude Code | Cursor |
|---|---|---|
| Port (env) | 8777 (`CLAUDE_OFFICE_PORT`) | 8778 (`CURSOR_OFFICE_PORT`) |
| Connect | `Connect Claude Code.bat`, `py src\install_hooks.py` | `Connect Cursor.bat`, `py src\install_cursor_hooks.py` |
| Open | `ClaudeOffice.exe`, `scripts\start.bat` | `CursorOffice.exe`, `scripts\start_cursor.bat` |
| Hook | `src/claude_hook.py` (`--hook`) | `src/cursor_hook.py` (`--cursor-hook`) |
| Hooks live in | `~/.claude/settings.json` | `~/.cursor/hooks.json` |
| Saved jobs | `state.json` | `state-8778.json` |

Both offices are built from the same code (`server.py --cursor` is the second one, and `src/cursor_app.py` is `CursorOffice.exe`'s entry point), so themes and animation
stay the same. The Cursor office's page says Cursor in its labels, its boss has a dark cube for a head (with CURSOR on the
desk plate and a cube-and-pointer logo on the laptop, in the side panel, on the browser tab and on the exe) and its help desk has one screen, for cost (below), with no token meter. On a Mac, use
the `.command` files with the same names and `CursorOffice.app`, or `python3 src/server.py --cursor`.

Moved here from a build where the Cursor office ran from `ClaudeOffice.exe`? Run `Connect Cursor.bat` again: Cursor's hooks name the exe, and connecting replaces the old ones.

What the Cursor office shows differently, because of what Cursor's hooks can report:

- **The bubble shows the last finished tool**, not the one running. `postToolUse` is used because
  `preToolUse` can block: on Cursor's permission hooks, bad output from a hook blocks the action, and an
  "allow" could skip an approval you'd otherwise be asked for. The office never installs a permission hook.
- **No helpers.** `subagentStart` is a permission hook too, so a subagent's work isn't shown as its own character.
- **No mailroom trip for approvals.** Cursor has no event for "waiting for permission"; the worker
  goes to the mailroom when Cursor stops.
- **The slip shows your first prompt**, not the chat's name: the hook doesn't read Cursor's transcripts.

**Speed: workers start about a second after you send a prompt, sometimes more.** On Windows, Cursor runs each hook through
PowerShell and a new process starts for every event. Measured on a home PC: PowerShell alone about 590 ms, the hook about 260 ms
(exe or Python), about 940 ms together. Most of that is PowerShell, which Cursor chooses, so it can't be tuned from here.
Antivirus and company PowerShell policies can make it longer on a work PC. The hook posts over a plain socket and skips
loading `urllib` to keep its part small. With the office closed a post can take up to another half second before it gives up.
To time it, run the hook from Python with `subprocess.run`: PowerShell's `Start-Process -Wait` reads about 1 second whatever it runs.

**Cost (optional, off by default).** Cursor's hooks report no tokens or cost, so the help desk screen says **MY COST / OFF** until you turn this on. Two ways:

*Your Cursor login.* Click that screen and press **Show my cost**, or tick **Show my Cursor cost** in the office's Settings. It's remembered (`cursor-cost.json` beside the saved
jobs), so it's on whenever the office starts. The screen then shows what you've spent this billing cycle, the number on Cursor's
Settings → Plan & Usage page; click it for your limit and the reset date. It checks every 15 minutes. You don't log in to the office and it stores no
login: for each check it reads the token the Cursor app keeps in `state.vscdb` (read-only), and sends it only to `cursor.com` and
`api2.cursor.sh`, the addresses Cursor itself uses. It won't follow a redirect with it, and it's never written to a file, a log or the page.

Know what this is: **these are Cursor's private calls, not a documented API**, found by reading open-source tools such as
[CodexBar](https://github.com/steipete/CodexBar), so an update to Cursor can break them. It also has another program reuse your login token, so on a work
account check that your company allows it. If the screen shows ERROR or a wrong number, run `Check Cursor Cost.bat`
(`CursorOffice.exe --cost-check`): it writes what it finds to `cursor-cost-check.txt`, your own amounts and field names only, with no login, email, ids or team spend.
Newer Cursor builds save the login encrypted (a token starting `cursor-safe-storage:v1:` instead of the older dotted
kind), which only the Cursor app can open and which Cursor won't accept from anyone else. The office doesn't try to break
into it; the screen says *Cursor now keeps its login encrypted*. To get your cost back, give the office the same login
your browser uses for Cursor's Settings page:

1. In Chrome or Edge, sign in at `cursor.com` and open the dashboard (any cursor.com page you're signed in on works).
2. Press **F12** to open the developer tools, pick the **Application** tab (Firefox: **Storage**), and in the left
   column open **Storage → Cookies → `https://cursor.com`**.
3. Find the row named **`WorkosCursorSessionToken`** (usually near the bottom; its value starts `user_`). The column
   only shows the start of the value, which is about 600 characters long, so **double-click the Value cell** to select
   all of it and press **Ctrl+C**. (Or click the row once and copy the full value from the panel underneath.) The
   encoded form (`%3A%3A` in the middle) and the decoded one (`::`) both work.
4. In PowerShell, run this once, pasting the value between the quotes. It should answer *SUCCESS: Specified value was saved.*

```
setx CURSOR_SESSION_TOKEN "user_..."
```

5. **Close the Cursor office completely and open it again**: `setx` only reaches programs started after it. Make sure
   cost is on (the help desk screen's **Show my cost**, or **Show my Cursor cost** in Settings).
6. Run `Check Cursor Cost.bat`. `cursor-cost-check.txt` should start *Login: from your CURSOR_SESSION_TOKEN cookie*,
   followed by your spend. If it says *isn't a cursor.com session cookie*, part of the value was left out: copy it again.

The value is your whole cursor.com login, so treat it like a password: don't paste it into a chat, a ticket or a screenshot.
The office reads it fresh for each check and sends it only to `cursor.com` and `api2.cursor.sh`, as with the app's login. It
sits in your user environment variables in plain text, so on a work account check your company allows it. It expires after
a while (or when you sign out of cursor.com): the screen then shows ERROR, and you repeat steps 1 to 5.
`setx CURSOR_SESSION_TOKEN ""` removes it.

*A Team API key.* The documented route, which shows today's cost instead and wins if both are on. Your Cursor admin may have to create the key. Set it once, then reopen the Cursor office:

```
setx CURSOR_ADMIN_KEY "your-key"
```

The screen then shows your cost today (Eastern time, charged cents added up from Cursor's Team Admin API,
`/teams/filtered-usage-events`); click it for when it was last checked. It checks once an hour, as Cursor asks, so it can run behind.
With a key set, the Cursor office's server sends the key and your email
to `api.cursor.com`. It only ever asks for your own email (the one
Cursor's hooks report, or `CURSOR_COST_EMAIL` to set it yourself), never the whole team. Nothing is saved. The key sits in your user
environment variables in plain text, and `setx CURSOR_ADMIN_KEY ""` turns cost off.

**Either way, these are the only things in the office that use the internet**, and no prompts or tool activity are sent. The Claude office
never does any of this; it keeps its own token meter from local transcripts.

**Cursor can also load Claude Code's hooks** (a third-party hooks feature). If it does, `claude_hook.py`
sees Cursor's `cursor_version` field and drops the event, so Cursor work stays out of the Claude office.

**The Grok Build terminal app also reads `.cursor/hooks.json`.** `cursor_hook.py` drops an event when
`GROK_HOOK_EVENT` is set and `CURSOR_VERSION` is not. That means the terminal app ran it. Its sessions go to the
[Grok Build office](#grok-build-office) only.

Tested with simulated events built from Cursor's hooks docs (`py tests\sim_cursor_hooks.py`) and the built exe through PowerShell, not yet against Cursor itself.

## Grok Build office

Cursor is now Grok Build. The name changed on 2026-11-30. The Cursor office stays as it is. The Grok Build office is a
third, separate program: `GrokOffice.exe` / `GrokOffice.app`. It has its own port, jobs, window and icon. It works like the
Cursor office. Its boss has a teal cube for a head, with a white block on top.

| | Grok Build |
|---|---|
| Port (env) | 8780 (`GROK_OFFICE_PORT`). Tests use 8792. Port 8779 is not used, because the Usage Widget holds it. |
| Connect | `Connect Grok Build.bat`, `py src\install_grok_hooks.py` |
| Disconnect | `Disconnect Grok Build.bat`, `py src\install_grok_hooks.py --uninstall` |
| Open | `GrokOffice.exe`, `scripts\start_grok.bat` (Mac: `GrokOffice.app`, `python3 src/server.py --grok`) |
| Hook | `src/grok_hook.py desktop\|tui` (`--grok-hook desktop\|tui`) |

Grok Build has two apps. Each app has its own hook files. The installer connects both:

- **The desktop app** (Cursor renamed) reads `~/.cursor/hooks.json`. The installer adds its entries next to the other
  entries in that file. It does not change the entries of the Cursor office. It hooks the same five events as the Cursor office.
- **The terminal app** reads `~/.grok/hooks/*.json`. The installer writes `~/.grok/hooks/grok-office.json`. That whole
  file belongs to the office. `--uninstall` deletes it. It hooks `UserPromptSubmit`, `PostToolUse`, `PostToolUseFailure`,
  `Stop` and `SessionEnd`. It never hooks `PreToolUse`, because that event can block a tool.

`--project C:\path\to\repo` writes `<repo>/.cursor/hooks.json` and `<repo>/.grok/hooks/grok-office.json` instead. The
terminal app runs the hooks of a project only after you trust the folder. Run `/hooks-trust` in the terminal app to do
this. Do not commit these two files. They contain paths from your PC. `--print` shows the hooks and changes nothing. The
installer makes a backup of each file before it changes it.

The hook always exits 0. Its reply is JSON that changes nothing (`{}`, or `{"continue": true}` for the desktop prompt).

**No cost screen and no internet.** The help desk counter has no screens. The Settings panel has no cost checkbox. The
office never connects to the internet.

**Both offices show desktop chats when both are connected.** The desktop app is Cursor renamed. Cursor and Grok Build
both read `~/.cursor/hooks.json`. The installers tell you when the file connects both offices.

**One event, one report.** The terminal app also reads `.cursor/hooks.json` and Claude Code's `.claude/settings.json`.
The terminal app sets `GROK_HOOK_EVENT` for each hook. We assume that the desktop app always sets `CURSOR_VERSION` (not yet checked on Grok Build). So:

- The office's desktop entry stays quiet when `GROK_HOOK_EVENT` is set and `CURSOR_VERSION` is not. The terminal entry
  reports that event.
- `cursor_hook.py` does the same. The Cursor office does not get terminal sessions.
- `claude_hook.py` stays quiet when `GROK_HOOK_EVENT` is set. The Claude office does not get Grok Build sessions.

The office reads the fields of the terminal app in camelCase (`hookEventName`, `sessionId`, `toolName`, `toolInput`). The
docs do not give all the fields and tool names. The hook tries the usual names (for example `bash`, `read_file`,
`edit_file`) and changes them to names that the speech bubbles know.

On Windows, the shell of the terminal app is not known. It can be cmd, sh or PowerShell. So the terminal command
uses forward slashes. A path with a space changes to its short 8.3 name, with no quotes. If the path has no 8.3 name, or on a Mac,
the path is in quotes.

Tested with simulated events built from Grok Build's hooks docs (`py tests\sim_grok_hooks.py`), not yet against Grok Build itself.

## Test from a command prompt

```
py src\office.py start "Build the login page"
py src\office.py trouble -m "Tests failed"
py src\office.py working -a "Editing app.js"
py src\office.py wait -m "Your turn!"
py src\office.py done            (newest job; or give an id, or "all")
py src\office.py list
py src\office.py usage           (today's tokens and cost; "usage reset" starts over)
py src\office.py demo            (a 90-second show with three workers)
```

`py tests\sim_hooks.py` simulates Claude Code sessions through the real hook script against a test
office on port 8790 (it starts one if needed) and checks session names on the slips and that a
team lead waits for its helpers in the meeting room, and that each subagent keeps its own
character. It prints `all passed` or the failures. `py tests\sim_cursor_hooks.py` does the same for the
Cursor hook and installer on port 8791. To send `office.py` to the Cursor office, set `CLAUDE_OFFICE_PORT=8778` for that command.

## Settings (right-hand panel)

Chime when someone waits, soft blips on start/finish, the Viking horn when an adventurer is
summoned (Might & Mayhem only), re-chime every 5 minutes while anyone waits, and desktop
notifications. Stored in the browser. **Done ✓** on a card ends
that task; **Find** highlights the worker. The timer on a card counts working time only: it
stops while the job waits on you and picks up where it left off when work resumes. Hover or click a worker to see what they're up to.
A worker whose Claude has gone quiet for 5 minutes dozes at their station; jobs with no
news for 12 hours are sent home automatically. "Recently finished" says why each worker
went home (you said done, Done button, `/clear`, helper finished, 12 hours); it shows only
the last hour.

The office remembers its jobs in `%LOCALAPPDATA%\ClaudeOffice\state.json`, so restarting it
(or the exe quitting after its window closes) puts everyone back where they were.

## Token meter

The front of the help desk counter (in every theme) has two small screens: today's cost on the
left, today's input and output tokens on the right. A "+$0.04" floats up when the cost grows.
Click either screen for the details card: each model's replies, input tokens (split into new
input, cache writes and cache reads), output tokens and cost, plus a total. **Reset** starts the
count over from now until you close the office; **Esc** or ✕ closes the card.

- **Where the numbers come from:** Claude Code writes each reply's model and token counts to the
  session's transcript. When the office opens, the server reads every transcript under `~/.claude/projects` (or `CLAUDE_CONFIG_DIR`)
  changed today, so closing it doesn't lose today's count. After that, whenever a session's hook reports in, it reads the lines added
  to that transcript (and its subagents' transcripts) since it last looked. Each
  reply counts once. The test buttons and `office.py` have no transcript, so they never count.
- **Today:** the day is US Eastern time (daylight saving included) and starts over at midnight.
- **Cost** is at Anthropic's API list prices, from the `PRICES` table in `src/server.py`: cache
  writes at 1.25× input (5-minute cache) or 2× (1-hour cache), cache reads at the model's cache
  price, fast mode at 2×, US-only inference at 1.1×. On a Pro or Max plan it's what the same use would cost on the API, not
  what you pay. A model missing from the table counts its tokens but shows "no price" (and the
  total gets a "+"): add it to `PRICES` when a new model comes out or prices change.
- **Price updates:** The prices agree with the Claude pricing page of December 31, 2026. The table includes Opus 5.6,
  Sonnet 5.6, Fable 5.2, and Mythos 5.2. A new point release can use the price of an older model with a similar name.
  Thus, add each new model to `PRICES`. Then add its price to the check in `tests/sim_usage_widget.py`.
- **Memory only:** nothing is saved. Reopening the office counts today again from the
  transcripts, and a reset is forgotten too. A transcript you've deleted can't be counted.

`py src\office.py usage` prints the same numbers; `py src\office.py usage reset` resets them.

## Usage Widget

`UsageWidget.exe` / `UsageWidget.app` is a third, separate program: a small always-on-top window with no title bar. It needs neither office open
and installs no hooks. Drag it anywhere (it remembers the spot in `usage-widget.json`, beside the office's saved jobs), close it with the ×, and right-click it (Control-click on a Mac also works) for
**Always on top**, **Show my Cursor cost**, **Check Cursor now** and **Exit**. Only one copy runs at a time; it holds port 8779 to tell. Unbuilt, it's `py src\usage_widget.py`, or `python3 src/usage_widget.py` on a Mac.

On a Mac it uses a Python with `tkinter`, preferring Tk 8.6 or newer. Apple's own Python has an older Tk, which it only falls back to and which can draw windows badly; if that happens, install Python from python.org. With no such Python at all, it tells you what to install.

- **Claude:** today's cost and tokens, from every transcript under `~/.claude/projects` (or `CLAUDE_CONFIG_DIR`) changed today, looked at every 15 seconds. It uses the [token meter](#token-meter)'s
  counting and prices, so the same rules apply: API list prices, the day in Eastern time, and "in" includes cache writes and reads. It reads local files only and keeps only counts, in memory.
  It ignores the office's **Reset**, which only applies inside the office.
- **Cursor:** your spend this billing cycle, with your limit, its reset date and a bar. It's the Cursor office's [cost check](#cursor-office), with the same rules and the same saved setting (`cursor-cost.json`), so
  it's off until you turn it on here or there. Your login (or your `CURSOR_SESSION_TOKEN` browser cookie, when Cursor keeps its login encrypted) is read fresh for each check and never saved or logged, and it goes only to Cursor. Checks run every 15 minutes. A Team API key (`CURSOR_ADMIN_KEY`) shows today's cost instead;
  set `CURSOR_COST_EMAIL` too, because the widget gets no hooks to learn your email from. Cursor reports no tokens this way, so only the Claude row has them.

The exe is one file that unpacks itself to a temp folder, so it takes a few seconds to open.

## Contributing

Anyone can propose a change: fork the repo, push a branch, and open a pull request against
`main`. `.github/CODEOWNERS` makes @bsoverns the owner of every file, so every PR requests
their review, and the "Protect main" ruleset only lets a PR merge once the code owner has
approved it. Nobody pushes to `main` directly. Claude Code may squash-merge a PR it opened
only when the owner asked it to and CI has passed (see `AGENTS.md`).

## License

[MIT](LICENSE): use it, change it, share it, sell it; just keep the copyright notice. No warranty.

## Files

```
README.md, LICENSE       this page and the MIT license
AGENTS.md, CLAUDE.md     rules for agents working in the repo (CLAUDE.md just imports AGENTS.md)
src/                     the program
  server.py              office state, worker rotation, HTTP API (/api/state long-poll, /api/hook, /api/cmd, /api/bye)
  index.html             the animated office, themes and side panel (canvas, no libraries)
  claude_hook.py         Claude Code hook: forwards trimmed events to the server; silent, always exits 0
  install_hooks.py       adds/removes the hooks in ~/.claude/settings.json or a project's settings.local.json
  cursor_hook.py         Cursor hook: translates events for the Cursor office; replies with harmless JSON, always exits 0
  install_cursor_hooks.py  adds/removes the hooks in ~/.cursor/hooks.json or a project's .cursor/hooks.json
  grok_hook.py           Grok Build hook (desktop and terminal apps): translates events for the Grok Build office; always exits 0
  install_grok_hooks.py  adds/removes the Grok Build hooks: ~/.cursor/hooks.json and ~/.grok/hooks/grok-office.json
  office.py              command-line control for testing
  app.py                 entry point of the standalone exe and the Mac app (window, --hook, --install, cmd)
  cursor_app.py          the same for CursorOffice.exe and CursorOffice.app: runs app.py as the Cursor office
  grok_app.py            the same for GrokOffice.exe and GrokOffice.app: runs app.py as the Grok Build office
  gamejam_app.py         GameJamOffice.exe: a separate office for one project and its team (docs/GAME_JAM_OFFICE.md)
  team.json              the Game Jam office's team: names, titles, models and who reports to whom
  usage_widget.py        UsageWidget.exe: the small cost window, using Usage and CursorCost from server.py
scripts/                 scripts you run
  start.bat              starts the server and opens the page
  start_cursor.bat       the same for the Cursor office (port 8778)
  start_grok.bat         the same for the Grok Build office (port 8780)
  build.bat              builds ClaudeOffice.exe, CursorOffice.exe, GrokOffice.exe and UsageWidget.exe in dist/, each with its zip
  build_gamejam.bat      builds GameJamOffice.exe; with "deploy" also copies it to ..\@ActiveInProduction\GameJamOffice
  copy_widget.ps1        run by build.bat on main: copies the widget to ..\@ActiveInProduction\UsageWidget
  build_mac.sh           builds ClaudeOffice.app, CursorOffice.app, GrokOffice.app and UsageWidget.app in dist/, each with its zip
package/                 shipped inside the zips next to the exe
  Connect Claude Code.bat, Disconnect Claude Code.bat   (ClaudeOffice.zip)
  Connect Cursor.bat, Disconnect Cursor.bat, Check Cursor Cost.bat   (CursorOffice.zip)
  Connect Grok Build.bat, Disconnect Grok Build.bat   (GrokOffice.zip)
  mac/                   the Mac apps' launchers, Info.plist and the same Connect/Disconnect files as .command
tools/
  make_icon.py           draws office.ico for the build (office.icns with --icns; the Cursor cube with --cursor; the Grok Build cube with --grok)
tests/
  sim_hooks.py           simulated sessions through the hook against a test office on port 8790
  sim_cursor_hooks.py    simulated Cursor chats, the installer and PowerShell piping against a test office on port 8791
  sim_grok_hooks.py      simulated Grok Build chats (both apps), the installer and the shells against a test office on port 8792
  sim_gamejam.py         the Game Jam office's team, log, port and installer against a test office on port 8793
  sim_usage_widget.py    the widget's numbers on made-up transcripts, with no window or internet
docs/
  CONNECT_A_PROJECT.md   setup for a new PC, global or per-project, with a paste-in prompt
  images/hero-hq.png     the README's snapshot (Hero HQ, demo jobs on a test office)
.github/                 CI build + release, PR auto-assign, CODEOWNERS
.githooks/               pre-push guard that refuses pushes to main; commit-msg strips session links
```

## How Claude events map

| Hook event | Effect |
|---|---|
| `UserPromptSubmit` | New job or resume; "done"/"thanks"/"task complete" ends it |
| `PreToolUse` | Working; bubble shows the tool |
| `PostToolUseFailure` | Troubleshooting desk (an interrupt → mailroom) |
| `Notification`, `Stop` | Mailroom, waiting on you. With helpers still out, `Stop` keeps the lead working in the meeting ("Waiting for N helpers") and an idle `Notification` is ignored; a permission request still goes to the mailroom |
| `SubagentStart` / `SubagentStop` | A helper is paged to the meeting room by the team lead / goes back on break. When the last helper is back and the lead's turn had ended, the lead waits on you in the mailroom (also if its helpers go quiet for 10 minutes, e.g. a lost `SubagentStop`) |
| `SessionEnd` | `/clear`, `/logout` or exiting at the prompt: back to the break room. Any other end (e.g. the app closing an idle session): keeps waiting until you say done |

All hooks are async and time-stamped, so the server ignores events that arrive out of order.

The slip title is the session's name: the hook reads the end of the session transcript
(`transcript_path`, up to 2 MB) for the last rename (`custom-title`), else the app's own title
(`ai-title`), and sends it as `session_title`. A rename shows on the next event. Without a name
the title is your first prompt; helpers are titled "<type> helper for: <session name>".

A subagent's name and task come from its description: the hook reads
`<session>/subagents/agent-<id>.meta.json` beside the transcript on each subagent event and sends
it as `agent_description` (with the file's `toolUseId` as `agent_tool_use_id`). The server matches
that id to the lead's own `Agent` call (its `name`, else a leading "Name:" in its `description`);
with no id yet it guesses the oldest call of that agent type, and drops the guessed name if the
description has no "Name:". Calls that never start are dropped after 10 minutes or at your next
prompt; a subagent's own `Agent` calls are never taken as the lead's. Named subagents are keyed by name, others
by agent id. A new subagent gets a random free character no live session has linked; if none is
left, one linked to another session's idle agent, then any free one; with nobody free it queues.
