// Ajoute l'envoi d'images (champ media_url) au pont WhatsApp du bot Chlomo.
const fs = require("fs"), cp = require("child_process");
const F = "/opt/bots/whatsapp-bot/index.mjs";
let s = fs.readFileSync(F, "utf8");
if (s.includes("sendMedia(")) { console.log("DEJA PATCHE"); process.exit(0); }
const old = "await humanSend(m.jid, m.text)";
const n = s.split(old).length - 1;
if (n !== 1) { console.log("ABANDON: motif trouve " + n + " fois"); process.exit(1); }
fs.copyFileSync(F, F + ".avant-images");
s = s.replace(old, "await (m.media_url ? sendMedia(m.jid, m.media_url, m.text) : humanSend(m.jid, m.text))");
s += `
// Envoi d'une image (aperçu direct dans WhatsApp, fichier original sans recompression par le bot).
async function sendMedia(jid, url, caption) {
  const r = await fetch(url);
  if (!r.ok) throw new Error("image HTTP " + r.status);
  const buf = Buffer.from(await r.arrayBuffer());
  const sent = await sock.sendMessage(jid, { image: buf, caption: caption || undefined });
  if (sent?.key?.id) { sentByBridge.add(sent.key.id); return [sent.key.id]; }
  return [];
}
`;
fs.writeFileSync(F.replace(/\.mjs$/, ".nouveau.mjs"), s);
try { cp.execSync("node --check " + F.replace(/\.mjs$/, ".nouveau.mjs"), { stdio: "pipe" }); }
catch (e) { console.log("ABANDON: erreur de syntaxe " + String(e.stderr).slice(0, 200)); process.exit(1); }
fs.renameSync(F.replace(/\.mjs$/, ".nouveau.mjs"), F);
console.log("PATCH OK (sauvegarde: index.mjs.avant-images) - redemarrer bot-chlomo");
