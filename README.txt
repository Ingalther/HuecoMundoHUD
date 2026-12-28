HUECO MUNDO HUD  -  a Bleach / Ulquiorra Cifer themed TF2 HUD
Made by Ingalther  -  version 1.6.4
==============================================================

Black sky, a crescent moon, bone-white dunes and emerald tear marks: torn manga pieces in
black, bone white and emerald.

INSTALLATION
------------
1) On GitHub: Code > Download ZIP, then extract it.
2) Put the extracted folder (HuecoMundoHUD-main) into
   ...\steamapps\common\Team Fortress 2\tf\custom\
   resource, scripts, materials and info.vdf must sit directly inside it.
3) Remove any other HUD from custom and restart TF2.

Linux / Steam Deck: the same, with two differences.
- The folder is ~/.local/share/Steam/steamapps/common/Team Fortress 2/tf/custom/
  (Steam from Flatpak: ~/.var/app/com.valvesoftware.Steam/.local/share/Steam/steamapps/...).
- Rename the extracted folder to huecomundo-hud: TF2 on Linux can leave out a folder with capital
  letters in its name. ./update.sh (see UPDATING) does that for you.

WHAT'S IN IT
------------
- Main menu: Hueco Mundo by night with Las Noches and the ULQUIORRA logo. It changes by itself on
  full-moon nights, for Scream Fortress and for Smissmas. Two icons at its foot open the community
  server browser and the create-server window.
- All menus (loadout, backpack, crafting, scoreboard, class / team select...) in black, grey and
  emerald, with manga search bars in the backpack and the item picker.
- In game: your 3D model (or TF2's 2D class art) on a torn triangle with the health beside it,
  ammo on an ink blade, and ÜberCharge, metal, stickies and item meters as manga cards.
- Manga-style kill feed, damage numbers, target ID, death screen, win panel, notifications,
  Engineer / Spy menus and a hitmarker.

HUD SETTINGS
------------
"HUD Settings" in the main menu:
- Layout: CENTERED (default) or MINMODE       (console: cl_hud_minmode 0 / 1)
- Player: 3D MODEL or 2D IMAGE                (console: cl_hud_playerclass_use_playermodel 1 / 0)
- Meters (CENTERED layout): CENTER, CROSSHAIR, SIDE or SIDE ROWS: the shield / sticky, Uber, metal
  and item meters as cards in the middle, as thin rows under the crosshair, as cards over the ammo,
  or as thin rows over the ammo. Pick one, close TF2 and run update.bat.

GOOD TO KNOW
------------
- Interface files only (layouts, animations, images): nothing VAC looks at. The images use the
  path sv_pure allows, so the HUD works on Valve's casual servers too.
- No fonts to install: Bahnschrift, Segoe UI and Constantia come with Windows 10/11; on Linux the
  HUD uses fonts of its own (Barlow, Crimson Text), which come with it.
- On a 4:3, 5:4 or 3:2 screen run update.bat once: it moves the health card left there, clear of the
  flags, and on 5:4 it fits the scoreboard and the crafting page to the screen. It reads the resolution
  TF2 last ran at: after changing it, run update.bat again.
- Ammo or item cards gone in a match? Inspecting a teammate (F) hides them until that card
  closes; fire or tap F again.
- Damage number colours follow hud_combattext_red / _green / _blue; 46 214 140 matches the HUD.

UPDATING AND EDITING
--------------------
With TF2 closed, update.bat pulls the latest version and rebuilds the HUD (needs Git and Python 3
with Pillow and numpy). tools\build.py rebuilds it from TF2's current files; colours, layout and
artwork are all in tools\.
update.bat then checks the install: another HUD or a mod in tf\custom that replaces some of the
HUD's files is found and, if you agree, moved into tf\custom_disabled (nothing is deleted). What
it found is in hm_report.txt next to update.bat: send that file when you report a problem.
On Linux and the Steam Deck, open a terminal in the HUD's folder and run ./update.sh instead: it does
the same. It needs git and Python 3; Pillow and numpy it sets up by itself, in tools/.venv.
Your own files in the HUD's folder (configs, sounds...) stay through every update.

UNINSTALL
---------
Delete the HUD folder from tf\custom and restart TF2.
If you used update.bat, it also gave your desktop TF2 shortcut the HUD's icon; recreate the
shortcut in Steam (right-click TF2 > Manage > Add desktop shortcut) to get the stock one back.

Licence: CC BY-NC-SA 4.0 (see LICENSE.txt).
