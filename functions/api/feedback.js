// Góp ý (#9 bước 1): nhận góp ý từ trang, tạo issue trong repo riêng tư agile-prism-inbox để triage (PO 02/12), kèm email người gửi từ Cloudflare Access.
// Chỉ nhận ở đúng 2 host Development, Staging (Cloudflare Access chặn người ngoài ở đó); host khác (Production, URL bản thử khác) trả 404.
// Triage xong mới tạo hoặc nối issue việc ở repo công khai. Bước 2 mới có Production (Turnstile). Biến môi trường: GH_FEEDBACK_TOKEN (token agile-prism.pages.feedback, fine-grained, chỉ quyền Issues của repo inbox; tên cũ GH_ISSUES_TOKEN còn đọc tạm tới khi Cloudflare có tên mới).
const REPO = 'manhcuongdtbk/agile-prism-inbox';
const HOSTS = ['dev.agile-prism.pages.dev', 'staging.agile-prism.pages.dev'];
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });
// Chặn @tên, #số, owner/repo#số tự thành mention, link chéo (repo public, token của chủ repo): chèn ký tự rộng 0 sau @ và #
const safe = s => String(s ?? '').replace(/([@#])/g, '$1​');
// Ai gửi: hỏi chính Cloudflare Access (nó kiểm phiên đăng nhập trong cookie), không tin header client tự gửi
async function who(request, origin) {
  try {
    const r = await fetch(origin + '/cdn-cgi/access/get-identity', { headers: { Cookie: request.headers.get('Cookie') || '' } });
    if (!r.ok) return null;
    const j = await r.json();
    return j && j.email ? { email: String(j.email), name: String(j.name || '') } : null;
  } catch { return null; }
}
const cell = v => safe(v).replace(/[|\r\n]+/g, ' ').slice(0, 200);

export async function onRequestPost({ request, env }) {
  const url = new URL(request.url);
  if (!HOSTS.includes(url.hostname)) return json({ error: 'chưa mở ở đây' }, 404);
  // Chống gửi hộ từ trang khác (cookie Access có thể đi kèm): chỉ nhận cùng nguồn, đúng kiểu JSON
  if (request.headers.get('Origin') !== url.origin) return json({ error: 'sai nguồn gửi' }, 403);
  if (!(request.headers.get('Content-Type') || '').startsWith('application/json')) return json({ error: 'sai kiểu dữ liệu' }, 415);
  const token = env.GH_FEEDBACK_TOKEN || env.GH_ISSUES_TOKEN;
  if (!token) return json({ error: 'máy chủ chưa cấu hình' }, 503);
  let body;
  try { body = await request.json(); } catch { return json({ error: 'dữ liệu không đọc được' }, 400); }
  if (!body || typeof body !== 'object') return json({ error: 'dữ liệu không đọc được' }, 400);
  const text = String(body.text || '').trim();
  if (!text) return json({ error: 'chưa có nội dung' }, 400);
  if (text.length > 4000) return json({ error: 'dài quá 4000 ký tự' }, 400);
  const m = body.meta && typeof body.meta === 'object' ? body.meta : {};
  const rows0 = [['Môi trường', m.env], ['Commit', m.commit], ['Mục đang xem', m.muc], ['Đường dẫn', m.hash], ['Màn hình (CSS px)', m.man], ['Mật độ', m.matdo], ['Chiều', m.chieu], ['Cảm ứng', m.camung], ['Trình duyệt', m.trinhduyet], ['Hệ điều hành', m.he]];
  const id = await who(request, url.origin);
  const rows = rows0;
  const sender = id ? (id.email + (id.name ? ' (' + id.name + ')' : '')).replace(/[|\r\n]+/g, ' ').slice(0, 200) : 'chưa xác định';
  const one = text.replace(/\s+/g, ' ');
  const issue = {
    title: 'Góp ý: ' + safe(one.slice(0, 60)) + (one.length > 60 ? '…' : ''),
    body: safe(text) + '\n\n| Thông số | Giá trị |\n|---|---|\n| Người gửi | ' + sender + ' |\n' + rows.map(([k, v]) => `| ${k} | ${cell(v)} |`).join('\n') + `\n\n_Gửi từ nút Góp ý (${url.hostname})._`,
  };
  let r;
  try {
    r = await fetch(`https://api.github.com/repos/${REPO}/issues`, {
      method: 'POST',
      headers: { Authorization: `Bearer ${token}`, Accept: 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28', 'User-Agent': 'agile-prism-feedback', 'Content-Type': 'application/json' },
      body: JSON.stringify(issue),
    });
  } catch { return json({ error: 'không gọi được GitHub' }, 502); }
  if (!r.ok) return json({ error: 'GitHub trả lỗi ' + r.status }, 502);
  const j = await r.json().catch(() => ({}));
  return j.number ? json({ number: j.number }) : json({ error: 'GitHub trả dữ liệu lạ' }, 502);
}
