import test from 'node:test';import assert from 'node:assert/strict';import {solar,localClock} from './solar.mjs';
const instant=s=>new Date(s);
test('Egypt winter clock UTC+2 with seconds',()=>assert.equal(localClock(instant('2026-12-28T12:38:42Z')).time,'14:38:42'));
test('Egypt summer clock UTC+3',()=>assert.equal(localClock(instant('2026-07-15T12:38:42Z')).time,'15:38:42'));
test('Alexandria midday and midnight phase',()=>{assert.ok(solar(instant('2026-12-28T10:00:00Z')).alt>20);assert.ok(solar(instant('2026-12-28T22:00:00Z')).alt<-20)});
test('estimated sunrise and sunset ordered and near ordinary winter hours',()=>{let s=solar(instant('2026-12-28T10:00:00Z'));assert.ok(s.rise<s.set);assert.ok(s.rise.getUTCHours()>=4&&s.rise.getUTCHours()<=6);assert.ok(s.set.getUTCHours()>=14&&s.set.getUTCHours()<=16)});
test('sunrise uses the local calendar day around UTC midnight',()=>{const s=solar(instant('2026-12-27T22:30:00Z'));assert.equal(s.rise.toISOString().slice(0,10),'2026-12-28')});

test('24-hour clock in both languages: afternoon, midnight and morning',()=>{for(const lang of ['en','ar']){assert.equal(localClock(instant('2026-12-28T12:00:00Z'),lang).time,'14:00:00');assert.equal(localClock(instant('2026-12-27T22:00:00Z'),lang).time,'00:00:00');assert.equal(localClock(instant('2026-12-28T00:00:00Z'),lang).time,'02:00:00')}});
