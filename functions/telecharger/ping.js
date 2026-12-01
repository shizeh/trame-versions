export async function onRequestGet({ request }) {
  const u = new URL("/telecharger/android", request.url);
  const r = await fetch(u, { method: "GET" });
  let n = 0;
  const rd = r.body.getReader();
  for (;;) { const { done, value } = await rd.read(); if (done) break; n += value.length; }
  return new Response(JSON.stringify({ status: r.status, type: r.headers.get("content-type"), disp: r.headers.get("content-disposition"), length: r.headers.get("content-length"), received: n }), { headers: { "Content-Type": "text/plain" } });
}
