// Approximate set solids for camera-inside checks. Intentional set occlusion is declared per camera setup.
type Box = [number, number, number, number, number, number, string];
export const SOLIDS: Box[] = [
  [-6.1,-4.3,0,5.0,-4.6,-3.0,'city-block-west'],
  [-3.7,-1.9,0,3.8,-5.2,-3.1,'city-block-midwest'],
  [-1.0,1.0,0,5.6,-5.0,-3.4,'city-block-centre'],
  [2.1,3.9,0,4.4,-4.8,-3.2,'city-block-mideast'],
  [4.5,6.2,0,5.2,-4.3,-2.8,'city-block-east'],
  [-4.9,-4.1,0,2.7,-2.0,-1.2,'momentum-tree-west'],
  [-2.0,-1.2,0,2.8,-1.4,-0.6,'momentum-tree-midwest'],
  [1.4,2.2,0,2.8,-1.8,-1.0,'momentum-tree-mideast'],
  [4.3,5.2,0,2.8,-1.5,-0.7,'momentum-tree-east'],
  [-8.5,8.5,-0.1,1.35,-6.5,-5.1,'ocean-coastline'],
];
export const LOGIC_SOLIDS: Box[] = [];
export const GATE_WAIVERS: {key: string; kind: string; why: string}[] = [];
