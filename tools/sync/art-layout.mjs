// The production art layout of docs/160: art/<type>/ChN_<title>/<location or character>/<image>.png.
// Approved bindings, registers and briefs written before the move keep the paths they were approved with;
// artNow(path) is where that image lives today (tools/sync/art-layout-map.json, the same file as the game's
// art/layout-map.json). A path the map does not know comes back unchanged.
import fs from 'node:fs';

export const LAYOUT = JSON.parse(fs.readFileSync(new URL('./art-layout-map.json', import.meta.url), 'utf8'));
const TO = new Map(LAYOUT.moved.map((m) => [m.from, m.to]));
export const artNow = (p) => TO.get(p) || p;
