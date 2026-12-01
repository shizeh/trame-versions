// Téléchargement de Trame pour Android depuis l'adresse du site (trame.shizeh.com/telecharger/android) :
// le fichier reste dans la version « android » de trame-versions, cette fonction Cloudflare Pages
// le relaie tel quel, pour que le visiteur ne passe pas par GitHub.
const SRC = "https://github.com/shizeh/trame-versions/releases/download/android/Trame.apk";

async function serve(request) {
  const r = await fetch(SRC, { redirect: "follow" });
  if (!r.ok || !r.body) return Response.redirect(SRC, 302);
  const headers = new Headers({
    "Content-Type": "application/vnd.android.package-archive",
    "Content-Disposition": 'attachment; filename="Trame.apk"',
    "Cache-Control": "no-store",
  });
  const len = r.headers.get("content-length");
  if (len) headers.set("Content-Length", len);
  return new Response(request.method === "HEAD" ? null : r.body, { headers });
}

export const onRequestGet = ({ request }) => serve(request);
export const onRequestHead = ({ request }) => serve(request);
