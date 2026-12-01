// Story staging: the Animated Shorts Kit character rig is used only where it clarifies scale.
import {TOTAL, shotAt} from '../../engine/core/clock';
import {autoGaze} from '../../engine/core/staging';
import type {PersonP} from '../../engine/chars/rig';
import type {CarP, MeterP, Things} from '../../engine/kits/downtown/street';
import type {CartP} from '../../engine/kits/grocery/store';
export {TOTAL, shotAt};
export type Stage = {people: PersonP[]; carts: CartP[]; extra: string[]; cars: CarP[]; meters: MeterP[]; things: Things; clock: number; nStoryCars: number};

export function stage(f: number): Stage {
  const shot = shotAt(f).name;
  const people: PersonP[] = [];
  const meters: MeterP[] = [];
  if (shot === 'gravity') {
    people.push({who: 'youngman', p: [2.25, 0, 1.15], act: 'idle', gaze: 'cam'});
  }
  autoGaze(people, meters);
  return {people, carts: [], extra: [], cars: [], meters, things: {}, clock: f / 30, nStoryCars: 0};
}
