import {solar,localClock,ZONE} from './solar.mjs';
const $=id=>document.getElementById(id);
let lang='en';
function text(id,value){$(id).textContent=value}
function tick(){
 const now=new Date(), s=solar(now), loc=localClock(now,lang);
 text('clock',loc.time);$('clock').dateTime=now.toISOString();text('date',loc.date);text('offset',loc.offset);
 const localFormat=new Intl.DateTimeFormat(lang==='ar'?'ar-EG':'en-GB',{timeZone:ZONE,hour:'2-digit',minute:'2-digit',hourCycle:'h23',numberingSystem:'latn'});
 text('rise',localFormat.format(s.rise));text('set',localFormat.format(s.set));text('elevation',s.alt.toFixed(1)+'°');
 const isDay=s.alt>=-.833,isTwilight=s.alt>-12&&!isDay;
 const phase=isDay?['DAYLIGHT','نهار']:isTwilight?['TWILIGHT','شفق']:['NIGHT','ليل'];
 text('phase',phase[lang==='ar'?1:0]+' · '+(lang==='ar'?'تقديري':'ESTIMATED'));
 const x=500+Math.max(-1,Math.min(1,s.hourAngle/105))*415,y=Math.max(58,Math.min(331,330-s.alt*3.1));
 $('sun').setAttribute('transform','translate('+x+' '+y+')');$('sun').setAttribute('opacity',isDay?1:0);
 $('moon').setAttribute('opacity',isDay||isTwilight?0:1);
 $('stars').setAttribute('opacity',isDay?0:isTwilight?.35:.85);$('beacon').style.display=isDay?'none':'';$('beacon').setAttribute('opacity',isDay?0:1);
 $('sky-top').setAttribute('stop-color',isDay?'#273a43':isTwilight?'#242433':'#10151b');
 $('sky-bottom').setAttribute('stop-color',isDay?'#6e6953':isTwilight?'#78543b':'#242b2e');
}
$('lang').addEventListener('click',()=>{
 lang=lang==='en'?'ar':'en';document.documentElement.lang=lang;document.documentElement.dir=lang==='ar'?'rtl':'ltr';
 document.querySelectorAll('[data-en][data-ar]').forEach(el=>el.textContent=el.dataset[lang]);
 $('lang').textContent=lang==='en'?'العربية':'English';tick();
});
tick();let timer=setInterval(tick,250);document.addEventListener('visibilitychange',()=>{clearInterval(timer);if(!document.hidden){tick();timer=setInterval(tick,250)}});
