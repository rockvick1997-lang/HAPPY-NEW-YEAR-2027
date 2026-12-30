import {Body,MakeTime,GeoVector,Ecliptic,EclipticGeoMoon,SunPosition} from 'astronomy-engine';
const m=x=>((x%360)+360)%360;
/* Lahiri ayanamsa, and the mean lunar node */
export const aya=d=>{const T=(d-Date.UTC(2000,0,1,12))/864e5/36525;return 23.8570+1.39722*T+.00031*T*T};
const P=[Body.Mars,Body.Mercury,Body.Jupiter,Body.Venus,Body.Saturn];
export const trop=(d,k)=>{const t=MakeTime(d);if(k===0)return SunPosition(t).elon;if(k===1)return EclipticGeoMoon(t).lon;if(k<7)return Ecliptic(GeoVector(P[k-2],t,true)).elon;const T=(d-Date.UTC(2000,0,1,12))/864e5/36525;return m(125.04452-1934.136261*T+(k===8?180:0))};
/* 0 Sun 1 Moon 2 Mars 3 Mercury 4 Jupiter 5 Venus 6 Saturn 7 Rahu 8 Ketu, sidereal degrees */
export const sid=(d,k)=>m(trop(d,k)-aya(d));
