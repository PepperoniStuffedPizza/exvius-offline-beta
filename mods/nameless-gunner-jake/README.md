# Nameless Gunner Jake rework (drop-in data mod)

Gives Nameless Gunner Jake's 7★ form (unit 100012007) a new kit. It's made for **beta v0.1.90 with game data r34** and hasn't been tested on a phone yet.

## Install

The mod installs through the game's own data updater, the same `updates` folder the beta's "HOW TO INSTALL" guide uses. It works with a file manager on the phone or over USB.

1. In the game, use **Save management > Export save** and keep the file somewhere safe.
2. Fully close the Exvius beta.
3. Unzip `jake-mod-install.zip`. It contains `latest.json` and one `data_….zip` file. Don't rename or unzip the `data_….zip` file.
4. Copy both files into `Internal storage > Android > data > com.exvius.vision.elvlin > files > updates`.
5. Open the game. It reads the new `latest.json`, checks the pack and installs it like a normal data update.
6. Look at Nameless Gunner Jake's abilities and limit burst.

**To undo:** do the same with `jake-mod-undo.zip`. It installs the original r34 versions of the same files.

**After an official game data update:** the official update can replace these files and undo the mod. Only re-apply it if it's rebuilt for the new data. The mod raises the local data revision to 35, so if Elvlin later ships data revision 35 itself, the game may skip it. If that happens, use the official `update/latest.json` method from the beta's guide once Elvlin is past revision 36.

The game's data tables live in the app's private storage, so they can't be copied in directly. The data pack route is the only way in without root.

## The kit as built

| Kit entry | How it is built |
|---|---|
| Base stats (Lv 1) | HP 2377, MP 271, ATK 392, DEF 93, MAG 37, SPR 88. Max stats are scaled by the original growth. |
| AL Type Light Particle Beam (LB) | 50,000% partial unmitigated damage (70% DEF ignored) to all enemies; caster DEF and SPR −99% for 2 turns. Same at every LB level. |
| Flame / Ice / Electro / Light Assault | 23,000% elemental physical damage to all enemies; −129% resistance to that element for 3 turns; imbue for 3 turns. Electro: −50% paralysis resistance. Light: −50% blind resistance. |
| Break Style+ | 6 hits, 22,000% to one enemy; −89% ATK and MAG for 3 turns; enables Breakdown for 2 turns. |
| Breakdown | 6 hits, 22,000% to one enemy; −89% DEF and SPR for 3 turns. |
| Plasma Wave | 27 hits, 22,000% to all enemies; 14,000% to all enemies next turn; blind. |
| Alpha Cannon | 8 hits, 28,000% to one enemy; enables Last Shot and Fatal Barrage for 3 turns and boosts their modifiers by 8,000% for 3 turns. |
| Killer Assault | Cooldown: usable at the start, then every 4 turns. ATK +400% for 4 turns; enables Last Shot for 2 turns; Last Shot +40,000% for 1 turn. |
| Flawless Recklessness | Cooldown: usable at the start, then every 3 turns; 350 MP. 37,000% partial unmitigated fire/ice/lightning/water/wind/earth damage to all enemies; −90% resistance to those elements for 3 turns. |
| Determined Tactics | Active ability, 0 MP. All allies: +150% physical killer against 8 types (human, machina, beast, demon, dragon, undead, stone, aquatic) for 3 turns, and enables Reload for 3 turns. |
| Reload | Reduces cooldown turns. Only usable while Determined Tactics is active. |
| Who Needs Safety?! | Chain damage limit +100%; HP +2000, ATK +750, MP +300. |
| Weak Heart Strings ♡ | While Heavenly Technician Lid is in the party and not KO'd: physical and magic cover with 55% damage reduction, and 2000 LB fill every turn. |
| The Power to Lead | Human and machina killer +150%; immune to poison, sleep, confusion. |
| Trigger Finger | Triple cast for the assaults, Break Style+, Breakdown, Plasma Wave, Alpha Cannon, Flawless Recklessness, Last Shot and Fatal Barrage. |
| Marksman's Knack | Physical killers: machina 150%, human 150%, stone 100%, avian 100%, aquatic 75%. |
| Perfect Timing | ATK +100%, MP +50%, critical rate +20%, camouflage 50%. |
| You've Ticked Me Off! | At 50% HP or lower: ATK and DEF +250% for 2 turns. |
| Conversion | MP +30%, true doublehand +200%, true dual wield +100%, assault abilities +5,000%. |
| ABS Ring (TMR) | DEF 41, SPR 41; 30% MP absorb; 45% counter chance, up to 5 per turn, 800 LB fill. |
| AL-Type Magic Cannon (STMR) | ATK 243; LB damage +100%, ATK +1000, LB fill rate +200%. |

Learned at: Perfect Timing and Marksman's Knack Lv 1; Flame Assault 12; Ice Assault 25; You've Ticked Me Off! 38; Electro Assault 51; Light Assault 69; Break Style+ 80; Dual Wield (6★) 1; Plasma Wave 14; Alpha Cannon 29; Flawless Recklessness 43; Killer Assault 58; Determined Tactics 76; Trigger Finger 90; Conversion 101; Who Needs Safety?! 105; Weak Heart Strings 110; The Power to Lead 115. The 5★ and 6★ forms share this list.

## Not possible with the current game

- **Leader skill:** the game has no leader skills.
- **Overdrive:** the game has no Overdrive or action counter, so Determined Tactics is a normal ability, and its "3 times per quest" limit isn't applied.
- **"The Gathering" category:** it doesn't exist. Determined Tactics and Reload affect all allies or the caster instead.
- **Grandis-only refresh:** Reload reduces all of the caster's cooldowns.
- **Omni killer:** the active killer buff covers 8 monster types, physical only.
- **Smaller effects:** Weak Heart Strings covers all allies, not only Lid. Charm immunity, Flawless's 2-uses-per-battle limit, Killer Assault's half-MP cost and the separate elemental-chain limit are left out.
- **Alcryst upgrades:** they're switched off for the reworked abilities, because the upgraded versions would bring back the old kit.
- **Removed from his kit:** Dueling, Vaporiser, Force Charge, Force Boost, Wild Style, I'm Goin' All Out!, Tough Guy, Resistance Leader, I'll Show You My Guts!, Gun Mastery, AL Type Analysis Up, Camouflage and Flee.

`build_jake.py` rebuilds the zip from the r34 tables.
