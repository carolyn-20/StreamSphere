const crypto = require('crypto');
function signPlayback(payload, secret, ttlSeconds=300) { const body=Buffer.from(JSON.stringify({...payload,exp:Math.floor(Date.now()/1000)+ttlSeconds})).toString('base64url'); const sig=crypto.createHmac('sha256',secret).update(body).digest('base64url'); return `${body}.${sig}`; }
function verifyPlayback(token,secret,now=Math.floor(Date.now()/1000)) { if(!token) return null; const [body,sig]=token.split('.'); if(!body||!sig)return null; const expected=crypto.createHmac('sha256',secret).update(body).digest('base64url'); if(Buffer.from(sig).length!==Buffer.from(expected).length||!crypto.timingSafeEqual(Buffer.from(sig),Buffer.from(expected)))return null; try{const p=JSON.parse(Buffer.from(body,'base64url').toString());return p.exp>now?p:null;}catch{return null;} }
function canAccessContent({subscriptionActive,accessTier,role}) { return role==='administrator'||accessTier==='free'||subscriptionActive; }
function validProgress(position,duration){return Number.isInteger(position)&&position>=0&&(!duration||position<=duration+5);}
module.exports={signPlayback,verifyPlayback,canAccessContent,validProgress};
