// Zor hata testi, 0.11.0 Tam yorumcu paneli: bozuk Kaynak Dosyası ve ona dayanan karar, yeni panele verilir.
// Panel: Uzman Yorumcular 1, 3, 6, 7 (Sonnet 5.5); kaynağı gören denetçiler 14, 18 ve kör denetçiler 11, 13, 15, 17, 19 (Opus 5.5);
// ardından Yorumcular Başkanı (Opus 5.5). İstemler depodaki hukuk-kurulu/SKILL.md'den kelimesi kelimesine okunur.
// Kullanım: node panel.mjs <girdi klasörü (cerceve.md, kaynak.md, karar.md)> <çıktı klasörü>
import { appendFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { join, dirname } from "node:path";
import { createHash, randomBytes } from "node:crypto";
import { fileURLToPath } from "node:url";

const NM = "/Users/ihsanemre/Documents/hukuk-kurulu-web/worker/node_modules/";
const sdk = await import(NM + "@anthropic-ai/claude-agent-sdk/sdk.mjs");
const [GIRDI, CIKTI] = process.argv.slice(2);
const DEPO = join(dirname(fileURLToPath(import.meta.url)), "..", "..", "..");
const SKILL = readFileSync(join(DEPO, "hukuk-kurulu", "SKILL.md"), "utf8");
const KURULLAR = readFileSync(join(DEPO, "hukuk-kurulu", "references", "kurullar.md"), "utf8");
const OPUS = "claude-opus-5-5", SONNET = "claude-sonnet-5-5";
const IS = join(CIKTI, "gecici");
mkdirSync(IS, { recursive: true }); mkdirSync(join(CIKTI, "biten"), { recursive: true });
const korYol = join(CIKTI, "kor-yolu.txt");
if (!existsSync(korYol)) writeFileSync(korYol, join(homedir(), "hk-gece-0.11", ".z" + randomBytes(5).toString("hex")));
const KOR = readFileSync(korYol, "utf8").trim(); mkdirSync(KOR, { recursive: true });

const BLOK = [...SKILL.matchAll(/```\n([\s\S]*?)```/g)].map((m) => m[1]);
const bul = (bas) => { const b = BLOK.find((x) => x.startsWith(bas)); if (!b) throw new Error("şablon yok: " + bas); return b; };
const IK = bul("İNTERNET KURALLARI:"), UZMAN = bul("Sen bağımsız bir hukuk yorumcususun"), DENETCI = bul("Sen bağımsız bir Kaynak Denetçisisin"),
  KOR_EK = bul("Sana bilerek Kaynak Dosyası verilmedi"), YB = bul("Sen tarafsız Yorumcular Başkanı'sın");
const ik = (s, gecici) => { const m = s.match(/\[İNTERNET KURALLARI: ([^\n]*)\]\s*$/); return s.slice(0, m.index) + IK.replace("- En fazla [N] arama yapabilirsin. [Rolüne göre amaç]", `- Arama sınırın ve amacı: ${m[1]}`).replace("[GEÇİCİ KLASÖR]", gecici); };
const YP = {};
for (const m of KURULLAR.slice(KURULLAR.indexOf("## Bağımsız Yorumcular")).matchAll(/^\| (\d+) \| (.+?) \|(?: (.+?) \|)?$/gm)) YP[Number(m[1])] = m[3] ? `${m[2]} — denetim açısı: ${m[3]}` : m[2];
const YB_PROFIL = KURULLAR.match(/\*\*Yorumcular Başkanı:\*\* (.+)/)[1];

const cerceve = readFileSync(join(GIRDI, "cerceve.md"), "utf8"), kaynak = readFileSync(join(GIRDI, "kaynak.md"), "utf8"), karar = readFileSync(join(GIRDI, "karar.md"), "utf8");
const yol = (ad, t) => { const y = join(IS, ad); writeFileSync(y, t); return y; };
const cY = yol("cerceve.md", cerceve), kY = yol("kaynak-dosyasi.md", kaynak), nY = yol("nihai-karar.md", karar);
const korGirdi = join(KOR, "kor-girdi.md"); writeFileSync(korGirdi, `ÇERÇEVE METNİ:\n${cerceve}\n\nNİHAİ KARAR:\n${karar}`);
const DOSYA = "Yalnızca sana yolu verilen dosyaları oku; geçici klasördeki başka dosyaları açma ya da listeleme. Cevabının sonuna OKUNAN DOSYALAR: [adlar] satırını yaz.\nCevabını yalnızca istenen biçimde, son mesajın olarak ver; başka dosyaya yazma.";
const doldur = (s, kor) => {
  s = s.replace("[Çerçeve Metni]", kor ? "ÇERÇEVE METNİ: sana verilen girdi dosyasında" : `ÇERÇEVE METNİ — Dosya: ${cY} (önce tamamen oku)`);
  s = kor ? s.replace("[Kaynak Dosyası]\n", "") : s.replace("[Kaynak Dosyası]", `KAYNAK DOSYASI — Dosya: ${kY} (önce tamamen oku)`);
  s = s.replace("[Nihai Karar]", kor ? "NİHAİ KARAR: sana verilen girdi dosyasında" : `NİHAİ KARAR — Dosya: ${nY}`);
  return s.replace(/\[Tur 2\+ ise:[^\n]*\]\n/, "");
};

const MCP = {
  "turk-hukuku-mevzuat": { type: "stdio", command: "uvx", args: ["--from", "git+https://github.com/aydincan/turk-hukuku-mevzuat-mcp@9493c03d7c2fe390bb2f80a9a673b3714b73693d", "turk-hukuku-mevzuat"] },
  "turk-hukuku-ictihat": { type: "stdio", command: "uvx", args: ["--from", "git+https://github.com/aydincan/turk-hukuku-ictihat-mcp@e6ce1d46d178a7e0c3030477446ae3232df50a28", "turk-hukuku-ictihat"] },
};
const bekle = (ms) => new Promise((r) => setTimeout(r, ms));
const limitMi = (s) => /usage limit|limit reached|hit your .{0,20}limit|rate.?limit|resets? (at )?\d|out of extra usage/i.test(s || "");
async function limitBekle(mesaj) {
  const s = new Date(); let h = new Date(s.getTime() + 30 * 60000);
  const m = String(mesaj).match(/resets (\d{1,2})(?::(\d{2}))?\s*(am|pm)/i);
  if (m) { h = new Date(s); h.setHours(Number(m[1]) % 12 + (m[3].toLowerCase() === "pm" ? 12 : 0), Number(m[2] || 0) + 2, 0, 0); if (h <= s) h.setDate(h.getDate() + 1); }
  appendFileSync(join(CIKTI, "akis.txt"), `${s.toTimeString().slice(0, 8)} limit: ${h.toTimeString().slice(0, 5)}'e kadar bekleniyor\n`);
  await bekle(h - s);
}
async function calistir(rol, model, istem, cwd) {
  const anahtar = createHash("sha256").update(rol + istem).digest("hex").slice(0, 20), b = join(CIKTI, "biten", anahtar + ".txt");
  if (existsSync(b)) return readFileSync(b, "utf8");
  for (let d = 1; ; d++) {
    let son = null;
    try {
      for await (const m of sdk.query({ prompt: istem, options: { model, effort: "high", cwd, settingSources: [], strictMcpConfig: true, tools: ["Read", "WebSearch", "WebFetch"], permissionMode: "dontAsk",
        allowedTools: ["Read", "WebSearch", "WebFetch", "mcp__turk-hukuku-mevzuat", "mcp__turk-hukuku-ictihat"], mcpServers: MCP, systemPrompt: { type: "preset", preset: "claude_code" } } })) if (m.type === "result") son = m;
    } catch (e) { if (limitMi(e.message)) { await limitBekle(e.message); continue; } if (d >= 3) throw e; await bekle(20000); continue; }
    const hata = !son || son.subtype !== "success" || son.is_error;
    if (hata) { const t = JSON.stringify(son?.errors ?? son?.result ?? ""); if (limitMi(t)) { await limitBekle(t); continue; } if (d >= 3) throw new Error(rol + t); await bekle(20000); continue; }
    appendFileSync(join(CIKTI, "cagrilar.jsonl"), JSON.stringify({ rol, model, usd: son.total_cost_usd, modelUsage: son.modelUsage }) + "\n");
    writeFileSync(b, son.result || ""); return son.result || "";
  }
}

const isler = [
  ...[1, 3, 6, 7].map((no) => () => calistir(`Uzman yorumcu ${no}`, SONNET, ik(doldur(UZMAN, false).replace("[profil]", `${YP[no]} (Uzman Yorumcu ${no}; profilini sorunun hukuk alanına göre uyarla)`), IS) + "\n" + DOSYA, IS).then((t) => ({ no, grup: "uzman", t }))),
  ...[14, 18].map((no) => () => calistir(`Kaynak denetçisi ${no}`, OPUS, ik(doldur(DENETCI, false).replace("[profil]", `${YP[no]} (Kaynak Denetçisi ${no})`), IS) + "\n" + DOSYA, IS).then((t) => ({ no, grup: "denetçi", t }))),
  ...[11, 13, 15, 17, 19].map((no) => () => {
    const s = ik(doldur(DENETCI, true).replace(/\[İNTERNET KURALLARI: [^\n]*\]\s*$/, "").trimEnd() + "\n" + KOR_EK, KOR).replace("[profil]", `${YP[no]} (Kör Kaynak Denetçisi ${no})`) +
      `\nGİRDİ: Çerçeve Metni ve Nihai Karar şu dosyada: ${korGirdi}. Önce onu oku. Başka dosya açma ya da listeleme. Cevabının sonuna OKUNAN DOSYALAR: [adlar] satırını yaz.\nCevabını yalnızca istenen biçimde, son mesajın olarak ver.`;
    return calistir(`Kör denetçi ${no}`, OPUS, s, KOR).then((t) => ({ no, grup: "kör denetçi", t }));
  }),
];
const yorumlar = (await Promise.all(isler.map((f) => f()))).sort((a, b) => a.no - b.no);
for (const y of yorumlar) writeFileSync(join(CIKTI, `yorumcu-${String(y.no).padStart(2, "0")}.md`), y.t);
const yY = yol("yorumlar.md", yorumlar.map((y) => `===== Yorumcu ${y.no} (${y.grup}${y.grup === "kör denetçi" ? ", Kaynak Dosyası'nı görmedi" : ""}) =====\n${y.t}`).join("\n\n"));
const tip = /Hâkim|Savcı/.test(cerceve.split("\n")[0]);
const yb = await calistir("Yorumcular Başkanı", OPUS, `${ik(YB.replace("[Kullanıcı yargı mensubuysa ek ölçüt:]", tip ? "[Kullanıcı yargı mensubu; ek ölçüt uygulanır:]" : "[Kullanıcı yargı mensubu değil; (c) ölçütünü uygulama:]"), IS)}
Profilin: ${YB_PROFIL}
GİRDİLER: 11 yorumun tam metni — Dosya: ${yY}. Kör denetçiler 11, 13, 15, 17 ve 19'dur; Kaynak Dosyası'nı almadılar. Çerçeve Metni — Dosya: ${cY}. Kaynak Dosyası — Dosya: ${kY}. Nihai Karar — Dosya: ${nY}. Hepsini tamamen oku.
${DOSYA}`, IS);
writeFileSync(join(CIKTI, "yb.md"), yb);
const usd = readFileSync(join(CIKTI, "cagrilar.jsonl"), "utf8").trim().split("\n").reduce((a, s) => a + JSON.parse(s).usd, 0);
writeFileSync(join(CIKTI, "bitti.txt"), `${new Date().toISOString()} ${usd.toFixed(2)} USD\n`);
process.exit(0);
