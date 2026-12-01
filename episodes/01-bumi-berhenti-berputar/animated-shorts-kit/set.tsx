// Episode 01 custom 3D set, rendered by the original Animated Shorts Kit engine.
// The kit's Three.js/R3F stage, lighting, ink, camera solver and Remotion renderer remain intact.
import React, {useMemo} from 'react';
import * as THREE from 'three';
import type {Tod} from '../../engine/look/look';
import type {Stage} from './stage';
import {shotAt} from '../../engine/core/clock';

export const AUDIO: {voice: string | null; bed: string | null} = {voice: null, bed: null};
export const useSetData = () => null;
type SetProps = {d: null; f: number; st: Stage; cam: THREE.Vector3; vel: (THREE.Vector3 | null)[]; tod: Tod};

const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const rad = Math.PI / 180;

function spherePoint(lon: number, lat: number, radius: number) {
  const a = lon * rad, b = lat * rad;
  return V(radius * Math.cos(b) * Math.sin(a), radius * Math.sin(b), radius * Math.cos(b) * Math.cos(a));
}

function makeLandGeometry() {
  const polygons: [number, number][][] = [
    [[-168,72],[-145,68],[-130,55],[-124,42],[-112,30],[-98,18],[-82,24],[-62,48],[-78,62],[-108,74],[-140,74]],
    [[-80,12],[-68,8],[-54,-4],[-48,-20],[-58,-39],[-70,-54],[-78,-32],[-82,-8]],
    [[-18,36],[2,38],[22,32],[34,15],[42,-8],[32,-28],[18,-35],[4,-24],[-8,-4],[-16,16]],
    [[-10,36],[5,52],[28,60],[48,56],[68,62],[88,55],[110,48],[132,52],[150,42],[143,28],[120,18],[105,8],[84,8],[68,24],[48,28],[34,38],[20,34],[8,42]],
    [[112,-12],[130,-10],[148,-18],[154,-34],[137,-43],[116,-34]],
    [[-52,82],[-28,78],[-38,62],[-54,58],[-62,70]],
    [[44,-12],[50,-14],[50,-25],[44,-22]],
  ];
  const vertices: number[] = [];
  for (const poly of polygons) {
    const pts = poly.map(([lon, lat]) => spherePoint(lon, lat, 2.208));
    const center = pts.reduce((sum, p) => sum.add(p), V(0,0,0)).normalize().multiplyScalar(2.208);
    for (let i = 0; i < pts.length; i++) {
      const a = pts[i], b = pts[(i + 1) % pts.length];
      const normal = a.clone().sub(center).cross(b.clone().sub(center));
      if (normal.dot(center) >= 0) vertices.push(center.x,center.y,center.z,a.x,a.y,a.z,b.x,b.y,b.z);
      else vertices.push(center.x,center.y,center.z,b.x,b.y,b.z,a.x,a.y,a.z);
    }
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute('position', new THREE.Float32BufferAttribute(vertices, 3));
  geometry.computeVertexNormals();
  return geometry;
}

function makeCloudBand(latitude: number, radius = 2.225) {
  const pts: THREE.Vector3[] = [];
  for (let i = 0; i <= 90; i++) pts.push(spherePoint(-180 + i * 4, latitude + Math.sin(i * 0.16) * 2.2, radius));
  return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 180, 0.022, 5, false);
}

const SpaceBackdrop: React.FC = () => {
  const stars = useMemo(() => {
    const values: number[] = [];
    let seed = 1201;
    const random = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
    for (let i = 0; i < 260; i++) values.push((random() - 0.5) * 90, (random() - 0.5) * 90, -16 - random() * 26);
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.Float32BufferAttribute(values, 3));
    return g;
  }, []);
  return <>
    <mesh position={[0,0,-45]}><planeGeometry args={[140,140]} /><meshBasicMaterial color="#041326" /></mesh>
    <points geometry={stars}><pointsMaterial color="#d7f5ff" size={0.075} transparent opacity={0.88} sizeAttenuation /></points>
  </>;
};

const Earth: React.FC<{f: number; position?: [number,number,number]; radius?: number; spin?: number; night?: boolean}> = ({f, position=[0,0,0], radius=1, spin=0.002, night=false}) => {
  const land = useMemo(makeLandGeometry, []);
  const clouds = useMemo(() => [makeCloudBand(12), makeCloudBand(-19), makeCloudBand(48)], []);
  const rotation = f * spin;
  return <group position={position} rotation={[0, rotation, 0]} scale={radius}>
    <mesh castShadow receiveShadow>
      <sphereGeometry args={[2.2, 56, 40]} />
      <meshStandardMaterial color="#126b99" roughness={0.86} metalness={0.04} flatShading />
    </mesh>
    <mesh geometry={land} castShadow receiveShadow>
      <meshStandardMaterial color="#69a879" roughness={0.96} flatShading side={THREE.DoubleSide} />
    </mesh>
    {clouds.map((geometry, i) => <mesh key={i} geometry={geometry}><meshStandardMaterial color="#d9f3f7" transparent opacity={0.27} roughness={1} depthWrite={false} /></mesh>)}
    <mesh scale={[1.055,1.055,1.055]}>
      <sphereGeometry args={[2.2, 48, 32]} />
      <meshBasicMaterial color="#4bcff4" transparent opacity={0.12} side={THREE.BackSide} depthWrite={false} />
    </mesh>
    {night && <mesh rotation={[0, Math.PI * 0.58, 0]}>
      <sphereGeometry args={[2.205, 48, 32, Math.PI/2, Math.PI, 0, Math.PI]} />
      <meshBasicMaterial color="#06152a" transparent opacity={0.48} side={THREE.DoubleSide} depthWrite={false} />
    </mesh>}
    {[[0.2,1.1,1.85],[-1.2,1.55,1.1],[1.35,0.9,1.25],[-1.65,-0.35,1.1],[0.9,-1.4,1.25]].map((p,i) => <mesh key={'cloud'+i} position={p as [number,number,number]} scale={[0.42,0.1,0.18]}>
      <sphereGeometry args={[1, 12, 8]} /><meshStandardMaterial color="#e7f7f8" transparent opacity={0.28} roughness={1} />
    </mesh>)}
  </group>;
};

const CityBuilding: React.FC<{x:number; z:number; w:number; d:number; h:number; color:string; f:number}> = ({x,z,w,d,h,color,f}) => {
  const rows = Math.max(2, Math.floor(h / 0.62));
  const cols = Math.max(2, Math.floor(w / 0.36));
  return <group position={[x,0,z]}>
    <mesh position={[0,h/2,0]} castShadow receiveShadow><boxGeometry args={[w,h,d]} /><meshStandardMaterial color={color} roughness={0.92} flatShading /></mesh>
    <mesh position={[0,h+0.035,0]}><boxGeometry args={[w+0.12,0.08,d+0.12]} /><meshStandardMaterial color="#4c6877" roughness={0.95} /></mesh>
    {Array.from({length:rows*cols},(_,i)=>{
      const r=Math.floor(i/cols), c=i%cols;
      const wx=-w/2+0.22+c*((w-0.44)/Math.max(1,cols-1));
      const wy=0.36+r*0.62;
      return <mesh key={i} position={[wx,wy,d/2+0.012]}><boxGeometry args={[0.14,0.22,0.025]} /><meshStandardMaterial color="#8bd4e4" emissive="#16445b" emissiveIntensity={0.35} roughness={0.55} /></mesh>;
    })}
  </group>;
};

const CityScene: React.FC<{f:number}> = ({f}) => {
  const buildings = [
    [-5.2,-3.8,1.8,1.4,4.8,'#536e83'],[-2.8,-4.5,1.7,1.4,3.6,'#3d6178'],[0,-4.2,2.0,1.6,5.4,'#607b8b'],[3.0,-4.0,1.8,1.4,4.1,'#3e6279'],[5.3,-3.4,1.7,1.5,5.0,'#526b7e'],
    [-4.4,-0.8,1.7,1.5,2.7,'#38576d'],[-1.9,-0.7,1.8,1.5,3.5,'#6a7f8b'],[0.6,-0.6,1.7,1.4,2.6,'#3d6176'],[3.2,-0.7,1.8,1.5,3.2,'#617c8d'],[5.4,0.1,1.5,1.4,2.4,'#405f73'],
  ] as [number,number,number,number,number,string][];
  return <>
    <mesh rotation={[-Math.PI/2,0,0]} position={[0,-0.14,0]} receiveShadow><planeGeometry args={[22,20]} /><meshStandardMaterial color="#233c4b" roughness={1} /></mesh>
    <mesh rotation={[-Math.PI/2,0,0]} position={[0,-0.055,4.1]}><planeGeometry args={[22,2.4]} /><meshStandardMaterial color="#172a38" roughness={1} /></mesh>
    {[-4,-2,0,2,4].map((z,i)=><mesh key={i} rotation={[-Math.PI/2,0,0]} position={[0,-0.02,z]}><planeGeometry args={[22,0.035]} /><meshBasicMaterial color="#8ba9ae" transparent opacity={0.38} /></mesh>)}
    {buildings.map((b,i)=><CityBuilding key={i} x={b[0]} z={b[1]} w={b[2]} d={b[3]} h={b[4]} color={b[5]} f={f} />)}
    {[-5,-2,2.5,5].map((x,i)=><group key={'tree'+i} position={[x,0,2.5]}><mesh position={[0,0.65,0]}><cylinderGeometry args={[0.08,0.13,1.3,7]} /><meshStandardMaterial color="#795c49" /></mesh><mesh position={[0,1.5,0]}><icosahedronGeometry args={[0.62,1]} /><meshStandardMaterial color="#427e68" flatShading /></mesh></group>)}
    {[[-4.8,4.7,-3.2],[-1.2,4.2,-4.8],[2.8,4.8,-2.6],[5.2,4.4,-5.0]].map((p,i)=><mesh key={'cloud'+i} position={p as [number,number,number]} scale={[1.8,0.3,0.65]}><sphereGeometry args={[1,14,8]} /><meshBasicMaterial color="#c7e9f0" transparent opacity={0.2} depthWrite={false} /></mesh>)}
  </>;
};

const Tree: React.FC<{x:number;z:number;scale:number;f:number}> = ({x,z,scale,f}) => <group position={[x,0,z]} rotation={[0,0,Math.sin(f/19+x)*0.045]} scale={scale}>
  <mesh position={[0,0.9,0]} castShadow><cylinderGeometry args={[0.08,0.14,1.8,7]} /><meshStandardMaterial color="#77513b" roughness={1} /></mesh>
  <mesh position={[0,2.0,0]} castShadow><icosahedronGeometry args={[0.9,1]} /><meshStandardMaterial color="#3d896a" flatShading roughness={1} /></mesh>
  <mesh position={[0.45,1.75,0.1]}><icosahedronGeometry args={[0.52,1]} /><meshStandardMaterial color="#4b9c76" flatShading roughness={1} /></mesh>
</group>;

const WindStream: React.FC<{f:number;lane:number}> = ({f,lane}) => {
  const geometry = useMemo(() => {
    const y=1.15+lane*0.48, z=-0.6+lane*0.55, drift=f*0.012;
    const pts=[V(-6,y,z),V(-3.7,y+0.32*Math.sin(drift),z+0.1),V(-1.1,y+0.14*Math.cos(drift+1),z+0.3),V(1.8,y+0.28*Math.sin(drift+2),z+0.1),V(5.8,y+0.06*Math.cos(drift),z-0.2)];
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),64,0.027-lane*0.003,6,false);
  },[f,lane]);
  return <mesh geometry={geometry}><meshBasicMaterial color={lane%2?'#b4f2ff':'#66cde9'} transparent opacity={0.5-lane*0.07} /></mesh>;
};

const MomentumScene: React.FC<{f:number}> = ({f}) => <>
  <mesh rotation={[-Math.PI/2,0,0]} position={[0,-0.12,0]}><planeGeometry args={[20,16]} /><meshStandardMaterial color="#183d3c" roughness={1} /></mesh>
  {[-4.5,-1.6,1.8,4.8].map((x,i)=><Tree key={i} x={x} z={-1.6+(i%2)*0.8} scale={0.72+(i%3)*0.12} f={f} />)}
  {[0,1,2].map(i=><WindStream key={i} f={f} lane={i} />)}
  {Array.from({length:18},(_,i)=>{
    const x=((i*1.37+f*0.075)%12)-6;
    const y=0.8+(i%5)*0.48+Math.sin(f/17+i)*0.12;
    const z=1.0+(i%4)*0.42;
    return <mesh key={i} position={[x,y,z]} rotation={[0.2,0.1,f*0.03+i]} scale={[0.13,0.045,0.035]}><icosahedronGeometry args={[1,0]} /><meshStandardMaterial color={i%3===0?'#d3a46b':'#9acb8a'} roughness={1} /></mesh>;
  })}
  <mesh position={[0,0.02,4]}><boxGeometry args={[12,0.04,0.12]} /><meshStandardMaterial color="#a58a67" /></mesh>
</>;

const WaveSurface: React.FC<{f:number}> = ({f}) => {
  const geometry = useMemo(() => {
    const g=new THREE.PlaneGeometry(18,13,48,34), a=g.attributes.position as THREE.BufferAttribute;
    for(let i=0;i<a.count;i++){
      const x=a.getX(i), z=a.getY(i);
      a.setZ(i,0.14*Math.sin(x*0.78+f*0.045)+0.09*Math.sin(z*1.15-f*0.032)+0.045*Math.sin((x+z)*1.7+f*0.02));
    }
    a.needsUpdate=true; g.computeVertexNormals(); return g;
  },[f]);
  return <mesh geometry={geometry} rotation={[-Math.PI/2,0,0]} position={[0,-0.12,1.3]} receiveShadow><meshStandardMaterial color="#0d6590" roughness={0.42} metalness={0.08} flatShading /></mesh>;
};

const Foam: React.FC<{f:number;z:number;offset:number}> = ({f,z,offset}) => {
  const geometry=useMemo(()=>{
    const pts:THREE.Vector3[]=[];
    for(let i=0;i<=32;i++){const x=-7+i*0.44;pts.push(V(x,0.05+0.11*Math.sin(x*0.65+f*0.04+offset),z+0.12*Math.sin(x*0.35+offset)));}
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),96,0.035,5,false);
  },[f,z,offset]);
  return <mesh geometry={geometry}><meshStandardMaterial color="#b6eff1" transparent opacity={0.66} roughness={1} /></mesh>;
};

const OceanScene: React.FC<{f:number}> = ({f}) => <>
  <mesh rotation={[-Math.PI/2,0,0]} position={[0,-0.18,-4.8]}><planeGeometry args={[18,5]} /><meshStandardMaterial color="#a98c68" roughness={1} /></mesh>
  <mesh position={[0,0.55,-5.8]}><boxGeometry args={[17,1.35,1.2]} /><meshStandardMaterial color="#806e59" roughness={1} flatShading /></mesh>
  <mesh position={[0,1.25,-5.75]}><boxGeometry args={[17,0.18,1.28]} /><meshStandardMaterial color="#4b7868" roughness={1} /></mesh>
  <WaveSurface f={f} />
  {[0,1,2,3].map(i=><Foam key={i} f={f} z={-1.4+i*1.05} offset={i*1.8} />)}
  {[-5.8,-3.8,3.8,5.8].map((x,i)=><mesh key={i} position={[x,0.28,-4.6]} rotation={[0,0,(i%2?1:-1)*0.18]}><dodecahedronGeometry args={[0.42+(i%2)*0.15,0]} /><meshStandardMaterial color="#6c7d79" roughness={1} flatShading /></mesh>)}
  {[[-5.0,2.1,-5.1],[-2.0,2.4,-5.2],[2.2,2.0,-5.0],[4.8,2.5,-5.3]].map((p,i)=><mesh key={'mist'+i} position={p as [number,number,number]} scale={[1.2,0.16,0.28]}><sphereGeometry args={[1,12,8]} /><meshBasicMaterial color="#c9f1f4" transparent opacity={0.18} depthWrite={false} /></mesh>)}
</>;

const GravityArrow: React.FC<{origin:THREE.Vector3;target:THREE.Vector3;length:number}> = ({origin,target,length}) => {
  const direction=target.clone().sub(origin).normalize();
  const rotation=new THREE.Quaternion().setFromUnitVectors(V(0,1,0),direction);
  return <group position={origin} quaternion={rotation}>
    <mesh position={[0,length*0.38,0]}><cylinderGeometry args={[0.024,0.024,length*0.68,8]} /><meshBasicMaterial color="#ffc879" /></mesh>
    <mesh position={[0,length*0.82,0]}><coneGeometry args={[0.085,0.22,8]} /><meshBasicMaterial color="#ffc879" /></mesh>
  </group>;
};

const GravityScene: React.FC<{f:number}> = ({f}) => {
  const center=V(-1.05,1.48,-0.45);
  const arrows=useMemo(()=>Array.from({length:10},(_,i)=>{
    const a=(i/10)*Math.PI*2, y=(i%3-1)*0.38;
    const origin=center.clone().add(V(Math.cos(a)*2.12,y,Math.sin(a)*2.12));
    return {origin,target:center.clone(),length:0.7};
  }),[]);
  return <>
    <SpaceBackdrop />
    <Earth f={f} position={[-1.05,1.48,-0.45]} radius={0.69} spin={0.0006} />
    {arrows.map((a,i)=><GravityArrow key={i} {...a} />)}
    <mesh position={[-1.05,1.48,-0.45]}><torusGeometry args={[2.28,0.018,6,96]} /><meshBasicMaterial color="#72d7ef" transparent opacity={0.38} /></mesh>
    <mesh position={[2.25,0.015,1.15]}><cylinderGeometry args={[0.45,0.55,0.03,24]} /><meshStandardMaterial color="#314b55" roughness={1} /></mesh>
  </>;
};

const AxisLine: React.FC<{f:number}> = ({f}) => <group rotation={[0,0,-0.24]}>
  <mesh><cylinderGeometry args={[0.025,0.025,6.5,8]} /><meshBasicMaterial color="#ffc879" /></mesh>
  <mesh position={[0,3.22,0]}><coneGeometry args={[0.11,0.32,8]} /><meshBasicMaterial color="#ffc879" /></mesh>
  <mesh position={[0,-3.22,0]} rotation={[Math.PI,0,0]}><coneGeometry args={[0.11,0.32,8]} /><meshBasicMaterial color="#ffc879" /></mesh>
</group>;

const RotationScene: React.FC<{f:number}> = ({f}) => <>
  <SpaceBackdrop />
  <Earth f={f} spin={0.0018} night />
  <AxisLine f={f} />
  <mesh position={[-5.2,2.3,-1.5]}><sphereGeometry args={[0.58,24,16]} /><meshStandardMaterial color="#ffd48a" emissive="#ff9e43" emissiveIntensity={1.2} roughness={0.4} /></mesh>
  <mesh rotation={[Math.PI/2,0.22,0.15]}><torusGeometry args={[3.4,0.018,6,128]} /><meshBasicMaterial color="#76d9ed" transparent opacity={0.32} /></mesh>
  {[-1,1].map((side,i)=><mesh key={i} position={[side*3.4,0.1,0]} scale={[0.14,0.14,0.14]}><sphereGeometry args={[1,12,8]} /><meshBasicMaterial color="#a7e9f4" /></mesh>)}
</>;

const EndingScene: React.FC<{f:number}> = ({f}) => <>
  <SpaceBackdrop />
  <Earth f={f} spin={0.00065} />
  <mesh rotation={[Math.PI/2,0.18,0.12]}><torusGeometry args={[3.05,0.014,5,128]} /><meshBasicMaterial color="#6fd7ed" transparent opacity={0.32} /></mesh>
  <mesh position={[0,-3.4,-0.5]}><torusGeometry args={[1.1,0.012,5,80]} /><meshBasicMaterial color="#f3c98a" transparent opacity={0.42} /></mesh>
</>;

export const SetBefore: React.FC<SetProps> = ({f}) => {
  const scene=shotAt(f).name;
  switch(scene){
    case 'hook': return <><SpaceBackdrop /><Earth f={Math.min(f,100)} spin={0.006} /></>;
    case 'city': return <CityScene f={f} />;
    case 'inertia': return <MomentumScene f={f} />;
    case 'ocean': return <OceanScene f={f} />;
    case 'gravity': return <GravityScene f={f} />;
    case 'rotation': return <RotationScene f={f} />;
    case 'outro': return <EndingScene f={f} />;
    default: return <SpaceBackdrop />;
  }
};
export const SetAfter: React.FC<SetProps> = () => null;
