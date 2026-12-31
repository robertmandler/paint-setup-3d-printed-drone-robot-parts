// The stops along the air line, in the order the air meets them. dir = where the camera stands, in shop directions (x across, y toward the back is minus, z up).
export const STOPS = [
 { id: 'overview', name: 'The whole line', dir: [-1, -1.15, .62], what: 'Air starts at the compressor on the left, crosses the ceiling, gets cleaned on the far wall, and ends at the paint gun outside.', spec: 'Tap any part to see what it is' },
 { id: 'compressor', name: 'Compressor and tank', dir: [-1, -.55, .25], what: 'Makes the air and stores it. The tank fills to 175 psi, and stops by itself.', spec: 'Ingersoll Rand TS4N5, 80 gallons', note: 'It sits on its shipping pallet here. Ingersoll Rand says never to run it that way.' },
 { id: 'tankvalve', name: 'Tank valve', dir: [-1, -.45, .45], min: .5, what: 'The shutoff. Close it before you work on anything after it.', spec: '1/2 in. outlet' },
 { id: 'nipple', name: 'Brass nipple', dir: [-.85, -.35, .7], min: .4, what: 'Joins the tank valve to the regulator. It holds the full tank pressure, so its rating matters.', spec: '1/2 in. male on both ends' },
 { id: 'regulator', name: 'Air regulator', dir: [-1, -.6, .3], min: .5, what: 'Lets only 120 psi into the line while the tank keeps its full 175. The filters need this. The first one is marked for 145 at most.', spec: 'Speedaire 4ZM22, takes up to 300 psi in', note: 'Test it: with no air running, the gauge must hold at 120 for five minutes.' },
 { id: 'gauge', name: 'Gauge', dir: [-1, -.25, .12], min: .28, what: 'Shows the pressure going into the line. It should read 120.', spec: '0 to 200 psi, 1/4 in. back mount' },
 { id: 'plug', name: 'Brass plug', dir: [1, -.6, .4], min: .4, what: 'The regulator has two gauge ports. This closes the one you do not use.', spec: '1/4 in. male' },
 { id: 'bushing', name: 'Brass bushing', dir: [-1, -.7, .45], min: .32, what: 'Steps the regulator outlet down to fit the hose.', spec: '1/2 in. male to 1/4 in. female' },
 { id: 'hose6', name: 'Six foot hose', dir: [-1, -.75, .35], what: 'Loose on purpose. The compressor shakes, and slack keeps that off the pipe.', spec: '3/8 in. rubber, 6 ft' },
 { id: 'coupling', name: 'Start of the blue line', dir: [-1, -.35, .4], min: .5, what: 'A second bushing, a black iron coupling, and the first MaxLine fitting.', spec: '1/2 in. to 3/4 in.' },
 { id: 'blueline', name: 'Blue line', dir: [-.75, -1, .28], what: 'Up the studs, along one ceiling joist, and down the far wall. The air cools on the way and drops its water. It falls an inch or two, so the water runs to the drain.', spec: 'RapidAir MaxLine, 3/4 in.' },
 { id: 'tooloutlet', name: 'Tool outlet', dir: [-1, -.45, .1], what: 'Quick air for tools. It comes before the filters, so never paint from it.', spec: 'Outlet block with a drain below' },
 { id: 'block', name: 'Drain block', dir: [-1, -.4, .1], min: .6, what: 'The low point of the line. Water collects here. Drain it every time you paint.', spec: 'MaxLine outlet block, brass drain valve' },
 { id: 'w80', name: 'First filter and paint pressure', dir: [-1, -.2, .12], min: .75, what: 'Catches water and dirt. The black knob on top sets the pressure for your paint gun.', spec: 'THB W80, bowl marked 145 psi and 140 °F' },
 { id: 'fm86', name: 'Fine filter', dir: [-1, -.1, .12], min: .75, what: 'Takes out the oil mist and fine dust the first filter misses.', spec: 'THB FM86' },
 { id: 'lm86', name: 'Dryer', dir: [-1, -.1, .1], min: .75, what: 'Beads soak up the last of the moisture. When they turn from blue to pink, change them.', spec: 'THB LM86, keep it under 125 °F' },
 { id: 'adapter', name: 'Small brass adapter', dir: [-1, -.8, .3], min: .3, what: 'From here on, the air is clean and dry.', spec: '3/8 in. male to 1/4 in. female' },
 { id: 'yellowhose', name: 'Yellow hose', dir: [-1, -.35, .3], what: 'Carries the clean air along the far wall, on wood pegs, up to the reel.', spec: 'Goodyear, 3/8 in. by 50 ft' },
 { id: 'quickconnect', name: 'Plug and coupler', dir: [-.55, -1, .15], min: .5, what: 'The plug goes on the reel, the coupler on the hose. They snap together.', spec: '1/4 in. threads' },
 { id: 'reel', name: 'Hose reel', dir: [-.45, -1, .12], what: 'Inside, above the garage door. Pull out what you need, and walk it back in.', spec: 'Allow 21 in. of height', note: 'The reel has not been chosen yet. This one is a stand-in.' },
 { id: 'hosedoor', name: 'Hose door', dir: [-.75, 1, .12], min: 1.1, what: 'A small framed opening with a flap outside, so the hose gets out and the rain stays out.', spec: 'Cut between two studs' },
 { id: 'reelhose', name: 'Reel hose', dir: [-1, .75, .28], what: 'The part you handle. It goes out the side of the building to the booth.', spec: 'Comes with the reel' },
 { id: 'gun', name: 'Paint gun', dir: [-.7, -1, .3], min: .9, what: 'Where all of it ends up: clean, dry air at the right pressure, to seal printed drone and robot parts from sun and moisture.', spec: 'Set its pressure on the first filter' },
 { id: 'booth', name: 'Paint booth', dir: [-1, .8, .45], what: 'Outside, so paint fumes stay away from the compressor. Its motor and switch can spark.', spec: 'Under the carport' }
];
export const EXTRA = { mount: 'block', }; // tap the wall board, get the drain block
