// Téléchargements depuis l'adresse du site (trame.shizeh.com/telecharger/…) : les fichiers restent
// dans les versions de shizeh/trame-versions, cette fonction Cloudflare Pages les relaie tels quels,
// pour que le visiteur ne passe pas par GitHub.
const R = "https://github.com/shizeh/trame-versions/releases/download";
const FILES = {
  android: { src: `${R}/android/Trame.apk`, name: "Trame.apk", type: "application/vnd.android.package-archive" },
  "linux-deb": { src: `${R}/linux/Trame.deb`, name: "Trame.deb", type: "application/vnd.debian.binary-package" },
  "linux-appimage": { src: `${R}/linux/Trame.AppImage`, name: "Trame.AppImage", type: "application/octet-stream" },
};

async function serve({ request, params }) {
  const f = FILES[params.fichier];
  if (!f) return new Response("Introuvable", { status: 404 });
  const r = await fetch(f.src, { redirect: "follow" });
  if (!r.ok || !r.body) return Response.redirect(f.src, 302);
  const headers = new Headers({
    "Content-Type": f.type,
    "Content-Disposition": `attachment; filename="${f.name}"`,
    "Cache-Control": "no-store",
  });
  const len = r.headers.get("content-length");
  if (len) headers.set("Content-Length", len);
  return new Response(request.method === "HEAD" ? null : r.body, { headers });
}

export const onRequestGet = serve;
export const onRequestHead = serve;
