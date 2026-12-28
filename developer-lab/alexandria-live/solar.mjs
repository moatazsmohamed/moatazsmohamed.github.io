// NOAA-style approximate solar equations. Coordinates refer to Alexandria city, not the viewer.
export const ZONE='Africa/Cairo';
const R=Math.PI/180, LAT=31.2*R, LON=29.9;
export function solar(now){
 const year=now.getUTCFullYear(), day=(Date.UTC(year,now.getUTCMonth(),now.getUTCDate())-Date.UTC(year,0,1))/86400000+1;
 const minutes=now.getUTCHours()*60+now.getUTCMinutes()+now.getUTCSeconds()/60;
 const gamma=2*Math.PI/365*(day-1+(minutes/60-12)/24);
 const eq=229.18*(.000075+.001868*Math.cos(gamma)-.032077*Math.sin(gamma)-.014615*Math.cos(2*gamma)-.040849*Math.sin(2*gamma));
 const dec=.006918-.399912*Math.cos(gamma)+.070257*Math.sin(gamma)-.006758*Math.cos(2*gamma)+.000907*Math.sin(2*gamma)-.002697*Math.cos(3*gamma)+.00148*Math.sin(3*gamma);
 const hourAngle=(((minutes+eq+4*LON)%1440+1440)%1440/4-180)*R;
 const alt=Math.asin(Math.sin(LAT)*Math.sin(dec)+Math.cos(LAT)*Math.cos(dec)*Math.cos(hourAngle))/R;
 const h=Math.acos((Math.cos(90.833*R)/(Math.cos(LAT)*Math.cos(dec)))-Math.tan(LAT)*Math.tan(dec))/R;
 const midday=720-4*LON-eq;
 const localParts=Object.fromEntries(new Intl.DateTimeFormat('en-CA',{timeZone:ZONE,year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(now).map(p=>[p.type,p.value]));
 const start=Date.UTC(Number(localParts.year),Number(localParts.month)-1,Number(localParts.day));
 return {alt,hourAngle:hourAngle/R,rise:new Date(start+(midday-4*h)*60000),set:new Date(start+(midday+4*h)*60000)};
}
export function localClock(now,lang='en'){
 const locale=lang==='ar'?'ar-EG':'en-GB';
 const format=(opts)=>new Intl.DateTimeFormat(locale,{timeZone:ZONE,...opts}).format(now);
 return {time:format({hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23',numberingSystem:'latn'}),date:format({weekday:'long',day:'numeric',month:'long',year:'numeric'}),offset:format({timeZoneName:'longOffset'}).match(/(?:GMT|غرينتش)[+−-]?[^\s]*/u)?.[0]??new Intl.DateTimeFormat('en-GB',{timeZone:ZONE,timeZoneName:'longOffset'}).formatToParts(now).find(x=>x.type==='timeZoneName').value};
}
