// Seven continuous camera takes, driven by word-aligned voiceover time.
import {K, type Take, type Kick, type Whip, type Flash, type Props} from '../../engine/camera/takes_api';
import {SHOT_REAL as R} from './timeline';

export const PROPS: Props = {
  earth: [[0,0,0], [2.6,2.6,2.6]],
  city: [[0,1.55,0], [6.5,3.4,5.6]],
  inertia: [[0,1.55,0], [6.2,2.9,2.8]],
  ocean: [[0,1.1,-0.5], [7.4,3.1,5.2]],
  gravity: [[0,1.35,0], [4.7,2.8,2.8]],
  rotation: [[0,0,0], [2.8,2.8,2.8]],
  outro: [[0,0,0], [2.6,2.6,2.6]],
};

export const TAKES: Take[] = [
  {name: 'hook', why: 'Establish the rotating planet, then let its rotation visibly arrest while the camera slowly pushes in.', keys: [
    K(R.hook, 'prop:earth', 'WS', 14, 8, 40, {push: 1.12, arc: 7, crane: 0.12, ease: 'io', occOK: true, dof: 5}),
  ]},
  {name: 'city', why: 'Aerial city reveal with layered buildings, atmosphere and cloud parallax.', keys: [
    K(R.city, 'prop:city', 'WS', 18, 32, 42, {push: 1.08, arc: -5, crane: 0.35, ease: 'io', occOK: true, dof: 6}),
  ]},
  {name: 'inertia', why: 'Lateral move through wind ribbons, trees and debris to make persistent momentum legible.', keys: [
    K(R.inertia, 'prop:inertia', 'WS', -12, 10, 40, {push: 1.08, arc: 6, crane: 0.05, ease: 'io', occOK: true, dof: 7}),
  ]},
  {name: 'ocean', why: 'Wide coastal surge; keep the coastline and scale visible rather than implying one uniform global tsunami.', keys: [
    K(R.ocean, 'prop:ocean', 'WS', 14, 20, 40, {push: 1.1, arc: -5, crane: -0.25, ease: 'io', occOK: true, dof: 6}),
  ]},
  {name: 'gravity', why: 'Keep the kit-rigged human silhouette and inward gravity vectors in the same readable composition.', keys: [
    K(R.gravity, ['prop:gravity', 'youngman'], 'WS', -12, 12, 42, {push: 1.07, arc: 5, crane: 0.05, ease: 'io', occOK: true, dof: 7}),
  ]},
  {name: 'rotation', why: 'Orbit around the globe while the axis and day-night terminator remain visible.', keys: [
    K(R.rotation, 'prop:rotation', 'WS', 22, 12, 40, {push: 1.08, arc: 6, crane: 0.18, ease: 'io', occOK: true, dof: 6}),
  ]},
  {name: 'outro', why: 'Resolve to a calm globe and hold the final spoken question without a premature cut.', keys: [
    K(R.outro, 'prop:outro', 'WS', 0, 8, 40, {push: 1.08, arc: 0, crane: 0, ease: 'out', occOK: true, dof: 6}),
  ]},
];

export const KICKS: Kick[] = [{t: 3.2, a: 0.035, z: 0.002}];
export const WHIPS: Whip[] = [{t: R.city, s: 0.45}, {t: R.inertia, s: -0.35}, {t: R.ocean, s: 0.3}];
export const FLASHES: Flash[] = [];
