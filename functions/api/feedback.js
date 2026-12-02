// Góp ý (#9 bước 1): nhận góp ý từ trang, tạo issue nhãn feedback, inbox trong repo.
// Chỉ chạy ở Development, Staging (đã có Cloudflare Access). Production trả 404 tới khi có nơi lưu riêng tư (bước 2).
// Biến môi trường: GH_ISSUES_TOKEN (fine-grained, chỉ quyền Issues của repo này).
const REPO = 'manhcuongdtbk/agile-prism';
const PROD = 'agile-prism.pages.dev';
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });
const cell = v => String(v ?? '').replace(/[|\r\n]+/g, ' ').slice(0, 200);

export async function onRequestPost({ request, env }) {
  const host = new URL(request.url).hostname;
  if (host === PROD) return json({ error: 'chưa mở ở bản chính thức' }, 404);
  const acc = request.headers.get('Cf-Access-Jwt-Assertion') || request.headers.get('Cf-Access-Authenticated-User-Email');
  if (!acc && !env.FB_ALLOW_NO_ACCESS) return json({ error: 'cần đăng nhập' }, 403);
  if (!env.GH_ISSUES_TOKEN) return json({ error: 'máy chủ chưa cấu hình' }, 503);
  let body;
  try { body = await request.json(); } catch { return json({ error: 'dữ liệu không đọc được' }, 400); }
  const text = String(body.text || '').trim();
  if (!text) return json({ error: 'chưa có nội dung' }, 400);
  if (text.length > 4000) return json({ error: 'dài quá 4000 ký tự' }, 400);
  const m = body.meta && typeof body.meta === 'object' ? body.meta : {};
  const rows = [['Môi trường', m.env], ['Commit', m.commit], ['Mục đang xem', m.muc], ['Đường dẫn', m.hash], ['Màn hình (CSS px)', m.man], ['Mật độ', m.matdo], ['Chiều', m.chieu], ['Cảm ứng', m.camung], ['Trình duyệt', m.trinhduyet], ['Hệ điều hành', m.he]];
  const issue = {
    title: 'Góp ý: ' + text.replace(/\s+/g, ' ').slice(0, 60) + (text.length > 60 ? '…' : ''),
    body: text + '\n\n| Thông số | Giá trị |\n|---|---|\n' + rows.map(([k, v]) => `| ${k} | ${cell(v)} |`).join('\n') + `\n\n_Gửi từ nút Góp ý (${cell(host)})._`,
    labels: ['feedback', 'inbox'],
  };
  const r = await fetch(`https://api.github.com/repos/${REPO}/issues`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${env.GH_ISSUES_TOKEN}`, Accept: 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28', 'User-Agent': 'agile-prism-feedback', 'Content-Type': 'application/json' },
    body: JSON.stringify(issue),
  });
  if (!r.ok) return json({ error: 'GitHub trả lỗi ' + r.status }, 502);
  const j = await r.json();
  return json({ number: j.number });
}
