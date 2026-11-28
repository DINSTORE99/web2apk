export default async function handler(req, res) {
  if (req.method !== "POST") return res.status(405).json({ error: "Method tidak diizinkan." });

  const { url, appName, packageName, theme, fullscreen } = req.body || {};
  let parsed;
  try { parsed = new URL(String(url || "")); } catch { return res.status(400).json({ error: "URL website tidak valid." }); }
  if (!["http:", "https:"].includes(parsed.protocol)) return res.status(400).json({ error: "URL harus menggunakan HTTP atau HTTPS." });

  const name = String(appName || "Aplikasi Saya").trim().slice(0, 40);
  const pkg = String(packageName || "id.din.aplikasi").trim();
  if (!/^[a-zA-Z][a-zA-Z0-9_]*(\.[a-zA-Z][a-zA-Z0-9_]*){1,5}$/.test(pkg)) {
    return res.status(400).json({ error: "Package name tidak valid. Contoh: id.din.aplikasi" });
  }
  const color = /^#[0-9a-fA-F]{6}$/.test(theme || "") ? theme : "#16a34a";

  const owner = process.env.GITHUB_OWNER;
  const repo = process.env.GITHUB_REPO;
  const token = process.env.GITHUB_TOKEN;
  const workflow = process.env.GITHUB_WORKFLOW_FILE || "build-apk.yml";
  const ref = process.env.GITHUB_REF || "main";
  if (!owner || !repo || !token) {
    return res.status(500).json({ error: "Konfigurasi GitHub belum lengkap. Atur GITHUB_OWNER, GITHUB_REPO, dan GITHUB_TOKEN di Vercel." });
  }

  const endpoint = `https://api.github.com/repos/${encodeURIComponent(owner)}/${encodeURIComponent(repo)}/actions/workflows/${encodeURIComponent(workflow)}/dispatches`;
  try {
    const response = await fetch(endpoint, {
      method: "POST",
      headers: {
        "Accept": "application/vnd.github+json",
        "Authorization": `Bearer ${token}`,
        "X-GitHub-Api-Version": "2022-11-28",
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        ref,
        inputs: {
          website_url: parsed.toString(),
          app_name: name,
          package_name: pkg,
          theme_color: color,
          fullscreen: fullscreen ? "true" : "false"
        }
      })
    });
    if (response.status !== 204) {
      const detail = await response.text();
      return res.status(502).json({ error: "GitHub gagal memulai proses build.", detail: detail.slice(0, 700) });
    }
    return res.status(200).json({
      ok: true,
      message: "Build berhasil dikirim ke GitHub Actions.",
      actionsUrl: `https://github.com/${owner}/${repo}/actions/workflows/${workflow}`
    });
  } catch (error) {
    return res.status(502).json({ error: "Tidak dapat menghubungi GitHub.", detail: error.message });
  }
}
