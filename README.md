# Flight Master: Forever, the addon

The route planner from [flightmasterforever.com](https://flightmasterforever.com/) inside World of Warcraft®: Forever: a
panel beside the world map with the same routes as the website, the route drawn on the map, and a small list of the
steps while you travel.

The flight master's own map also shows how long each flight takes. That can be turned off in the panel's settings.

It draws on [OpenMap](https://github.com/openmap-world/openmap)'s stitched map through that addon's API when it's
installed, and on the game's own map otherwise.

Unofficial, non-commercial fan project. Not affiliated with or endorsed by Blizzard Entertainment.

## Installing

Copy the `FlightMasterForever` folder into the game's `Interface/AddOns` folder. In the game, open the world map, or
type `/fmf`.

## The rules it keeps to

It follows Blizzard's
[UI Add-On Development Policy](https://us.forums.blizzard.com/en/wow/t/ui-add-on-development-policy/24534): free, plain
readable code, no ads or donation requests, and no Blizzard art in the folder (`Art/` holds the website's own icons,
made by `tools/art.py`). It only shows things: the player books every flight and casts every spell.

A hearthstone or travel item on cooldown is left out of the routes, unless it's ready within 10 minutes and still at
least a minute quicker with the wait counted in. A ready one also has to save at least a minute, here and on the
website. The website doesn't look at cooldowns: there you say yourself what's on cooldown.

## What's in here

| Path | What it is |
|---|---|
| `FlightMasterForever/` | the addon itself, as it goes into the game |
| `FlightMasterForever/Data.lua` | places, flights, fares, boats and roads. Written by `tools/data.py` from the website's own data: don't edit it |
| `FlightMasterForever/Router.lua` | the website's planner (`app.js`) in Lua. A change to one belongs in the other too |
| `FlightMasterForever/Character.lua` | what the game knows about the character: faction, spells, items, inn, learned flights |
| `FlightMasterForever/MapLayer.lua`, `Panel.lua`, `Trip.lua`, `Core.lua` | the route on the map, the panel, the trip list, and what they share |
| `tools/` | the scripts that build and test it |

## Building and testing

The addon's data, icons and expected answers come from the
[website's repository](https://github.com/flightmasterforever/flight-master-forever), so keep a copy of it beside this
one, or set `SITE` to its folder:

```
git clone --depth 1 https://github.com/flightmasterforever/flight-master-forever
git clone https://github.com/flightmasterforever/flight-master-forever-addon
cd flight-master-forever-addon
pip install lupa pillow playwright
playwright install chromium
python tools/data.py         # writes Data.lua
python tools/art.py          # draws Art/, after a change to the website's icons
python tools/test.py         # every trip, both factions, against the website's planner: expect "different 0"
python tools/game.py         # the addon in a stand-in for the game: a planning session and a trip
```

After the website's routes or data change: update the copy of the website, run `data.py`, bring `Router.lua` in step if
`app.js`'s planner changed, then run `test.py` and `game.py`.

The stand-in can't show what the real client does with its own templates and protected values, so try changes in the
game too.

## Making a release

Set the new version in `FlightMasterForever.toc`, commit, then:

```
git archive --format=zip -o FlightMasterForever-1.1.0.zip HEAD FlightMasterForever
```

## License and credits

- The addon's code and icons: All Rights Reserved.
- Dock, sailing-path and dungeon entrance positions come from OpenMap (MIT license, see
  `FlightMasterForever/LICENSE-OpenMap.txt`).
- World of Warcraft, Warcraft and Blizzard Entertainment are trademarks or registered trademarks of Blizzard
  Entertainment, Inc., in the U.S. and/or other countries.
