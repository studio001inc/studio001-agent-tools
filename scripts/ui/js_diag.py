"""Client-side live DNS-over-HTTPS (Cloudflare + Google failover) and IANA RDAP diagnostic JS."""

import re

DIAG_JS = r"""
  // ---------- Live DNS-over-HTTPS + RDAP Diagnostic ----------
  const FREE_DOMAINS = new Set([
    "gmail.com","googlemail.com","yahoo.com","yahoo.co.jp","outlook.com","hotmail.com","live.com",
    "msn.com","icloud.com","me.com","mac.com","proton.me","protonmail.com","aol.com","zoho.com",
    "gmx.com","gmx.net","fastmail.com","yandex.com","yandex.ru","naver.com","daum.net","hanmail.net",
    "qq.com","163.com","126.com","mail.com"
  ]);
  const DISPOSABLE_DOMAINS = new Set([
    "mailinator.com","guerrillamail.com","guerrillamail.net","sharklasers.com","tempmail.com",
    "temp-mail.org","10minutemail.com","yopmail.com","trashmail.com","throwawaymail.com",
    "getnada.com","dispostable.com","maildrop.cc","fakeinbox.com","mohmal.com","emailondeck.com",
    "mintemail.com","burnermail.io","tempail.com","getairmail.com","mytemp.email","mailsac.com"
  ]);
  const ROLE_PREFIXES = new Set([
    "info","hello","hi","hey","sales","support","admin","administrator","contact","help","billing",
    "accounts","accounting","finance","hr","jobs","careers","recruiting","team","press","media",
    "marketing","security","abuse","postmaster","hostmaster","webmaster","noreply","no-reply",
    "donotreply","do-not-reply","privacy","legal","compliance","office","enquiries","inquiries",
    "partners","partnerships","feedback","newsletter","notifications","ops","devops","it"
  ]);
  const EXEC_ROLE_PREFIXES = new Set(["founder","founders","ceo","cto","cfo","coo","owner"]);
  const NO_RDAP_TLDS = new Set(["so","io","de","jp","kr","cn","ru","eu","co","me","tv","cc"]);

  function isValidDomain(d) {
    return /^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)+$/.test(d);
  }

  function parseTarget(raw) {
    let v = String(raw || "").trim();
    if (!v) return { error: "Enter a domain (e.g. stripe.com) or email address (e.g. founder@stripe.com)." };
    v = v.replace(/^mailto:/i, "").trim();
    if (v.includes("@")) {
      const parts = v.split("@");
      if (parts.length !== 2 || !parts[0] || !parts[1]) {
        return { error: "Invalid email syntax. Example: founder@stripe.com" };
      }
      const local = parts[0].trim().toLowerCase();
      const domain = parts[1].trim().toLowerCase().replace(/\.+$/, "");
      if (!/^[a-z0-9.!#$%&'*+/=?^_`{|}~-]+$/i.test(local) || !isValidDomain(domain)) {
        return { error: "Invalid email or domain format. Example: founder@stripe.com" };
      }
      return { mode: "email", email: local + "@" + domain, local: local, domain: domain };
    }
    let d = v.replace(/^https?:\/\//i, "").split(/[/?#]/)[0].split(":")[0].toLowerCase().replace(/\.+$/, "");
    d = d.replace(/^www\./, "");
    if (!isValidDomain(d)) {
      return { error: "Enter a valid domain (e.g. apify.com) or email address (e.g. hello@notion.so)." };
    }
    return { mode: "domain", email: null, local: null, domain: d };
  }

  function unquoteTxt(raw) {
    const s = String(raw || "").trim();
    if (!s.startsWith('"')) return s;
    const chunks = [];
    const re = /"((?:\\.|[^"\\])*)"/g;
    let m;
    while ((m = re.exec(s)) !== null) {
      chunks.push(m[1].replace(/\\"/g, '"').replace(/\\\\/g, "\\"));
    }
    return chunks.length ? chunks.join("") : s.replace(/^"|"$/g, "");
  }

  async function fetchJsonTimeout(url, opts, ms) {
    const ctrl = new AbortController();
    const timer = setTimeout(function () { ctrl.abort(); }, ms);
    try {
      const res = await fetch(url, Object.assign({}, opts || {}, { signal: ctrl.signal }));
      if (!res.ok) throw new Error("HTTP " + res.status);
      return await res.json();
    } finally {
      clearTimeout(timer);
    }
  }

  async function queryDoH(name, type) {
    const q = encodeURIComponent(name);
    const t = encodeURIComponent(type);
    try {
      const cf = await fetchJsonTimeout(
        "https://cloudflare-dns.com/dns-query?name=" + q + "&type=" + t,
        { headers: { Accept: "application/dns-json" } },
        5500
      );
      return { resolver: "cloudflare-dns.com", data: cf };
    } catch (_) {
      const gg = await fetchJsonTimeout(
        "https://dns.google/resolve?name=" + q + "&type=" + t,
        { headers: { Accept: "application/json" } },
        5500
      );
      return { resolver: "dns.google", data: gg };
    }
  }

  async function queryRdap(domain) {
    const tld = domain.split(".").pop();
    if (NO_RDAP_TLDS.has(tld)) {
      return { available: false, reason: "IANA public RDAP is not published for ." + tld + " domains" };
    }
    try {
      const data = await fetchJsonTimeout("https://rdap.org/domain/" + encodeURIComponent(domain), {}, 6500);
      return { available: true, data: data };
    } catch (err) {
      return { available: false, reason: "RDAP unavailable for ." + tld + " (" + (err && err.message ? err.message : "unsupported") + ")" };
    }
  }

  function extractRdapSummary(rdapRes) {
    if (!rdapRes || !rdapRes.available || !rdapRes.data) {
      return { available: false, reason: (rdapRes && rdapRes.reason) || "RDAP unavailable" };
    }
    const d = rdapRes.data;
    let registrar = "Unknown";
    const entities = Array.isArray(d.entities) ? d.entities : [];
    for (const ent of entities) {
      const roles = Array.isArray(ent.roles) ? ent.roles : [];
      if (roles.includes("registrar")) {
        const vc = ent.vcardArray && Array.isArray(ent.vcardArray[1]) ? ent.vcardArray[1] : [];
        const fn = vc.find(function (row) { return Array.isArray(row) && row[0] === "fn" && row[3]; });
        if (fn) { registrar = String(fn[3]); break; }
        if (ent.handle) { registrar = "IANA #" + ent.handle; break; }
      }
    }
    const events = Array.isArray(d.events) ? d.events : [];
    function findEvent(act) {
      const ev = events.find(function (e) { return e && String(e.eventAction || "").toLowerCase() === act; });
      return ev && ev.eventDate ? String(ev.eventDate) : null;
    }
    const created = findEvent("registration");
    const expires = findEvent("expiration");
    const changed = findEvent("last changed");
    let ageYears = null;
    if (created) {
      const ts = Date.parse(created);
      if (!Number.isNaN(ts)) ageYears = Math.max(0, (Date.now() - ts) / (365.25 * 24 * 3600 * 1000));
    }
    return {
      available: true,
      registrar: registrar,
      created: created ? created.slice(0, 10) : "n/a",
      expires: expires ? expires.slice(0, 10) : "n/a",
      changed: changed ? changed.slice(0, 10) : "n/a",
      ageYears: ageYears,
      status: Array.isArray(d.status) ? d.status.slice(0, 4) : [],
    };
  }

  function parseMxRecords(ans) {
    return (ans || [])
      .filter(function (a) { return a && (a.type === 15 || a.type === "MX"); })
      .map(function (a) {
        const parts = String(a.data || "").trim().split(/\s+/);
        const prio = parseInt(parts[0], 10);
        const host = (parts[1] || parts[0] || "").toLowerCase().replace(/\.$/, "");
        return { priority: Number.isNaN(prio) ? 0 : prio, host: host, raw: a.data };
      })
      .sort(function (a, b) { return a.priority - b.priority; });
  }

  function parseSpf(txtList) {
    const spfs = txtList.filter(function (t) { return /^v=spf1(\s|$)/i.test(t.trim()); });
    if (!spfs.length) return { present: false, multiple: false, record: null, qualifier: "missing", lookupCount: 0, includes: [] };
    const rec = spfs[0].trim();
    let qualifier = "none";
    if (/(^|\s)-all(\s|$)/i.test(rec)) qualifier = "-all";
    else if (/(^|\s)~all(\s|$)/i.test(rec)) qualifier = "~all";
    else if (/(^|\s)\?all(\s|$)/i.test(rec)) qualifier = "?all";
    else if (/(^|\s)\+?all(\s|$)/i.test(rec)) qualifier = "+all";
    else if (/\bredirect=/i.test(rec)) qualifier = "redirect";
    const includes = [];
    const incRe = /\binclude:([^\s]+)/gi;
    let m;
    while ((m = incRe.exec(rec)) !== null) includes.push(m[1].toLowerCase());
    const lookupTokens = rec.match(/\b(include:|a(?::|\/|\s|$)|mx(?::|\/|\s|$)|ptr\b|exists:|redirect=)/gi) || [];
    return {
      present: true, multiple: spfs.length > 1, record: rec,
      qualifier: qualifier, lookupCount: lookupTokens.length, includes: includes,
    };
  }

  function parseDmarc(dmarcTxtList) {
    const recs = dmarcTxtList.filter(function (t) { return /^v=DMARC1\b/i.test(t.trim()); });
    if (!recs.length) return { present: false, record: null, policy: "missing", subdomainPolicy: null, pct: null, rua: null };
    const rec = recs[0].trim();
    const tags = {};
    rec.split(";").forEach(function (part) {
      const idx = part.indexOf("=");
      if (idx > 0) tags[part.slice(0, idx).trim().toLowerCase()] = part.slice(idx + 1).trim();
    });
    return {
      present: true, record: rec,
      policy: (tags.p || "none").toLowerCase(),
      subdomainPolicy: tags.sp ? tags.sp.toLowerCase() : null,
      pct: tags.pct || "100",
      rua: tags.rua || null,
    };
  }

  const STACK_RULES = [
    { name: "Google Workspace", cat: "Mail", src: "mx", re: /(aspmx\.l\.google\.com|googlemail\.com|smtp\.google\.com)/i },
    { name: "Microsoft 365", cat: "Mail", src: "mx", re: /(protection\.outlook\.com|mail\.eo\.outlook\.com)/i },
    { name: "Proton Mail", cat: "Mail", src: "mx", re: /protonmail\.ch/i },
    { name: "Zoho Mail", cat: "Mail", src: "mx", re: /mx\d*\.zoho\./i },
    { name: "Proofpoint", cat: "Mail", src: "mx", re: /pphosted\.com/i },
    { name: "Mimecast", cat: "Mail", src: "mx", re: /mimecast\.com/i },
    { name: "Barracuda", cat: "Mail", src: "mx", re: /barracudanetworks\.com/i },
    { name: "Fastmail", cat: "Mail", src: "mx", re: /messagingengine\.com/i },
    { name: "Cloudflare Email Routing", cat: "Mail", src: "mx", re: /mx\d*\.cloudflare\.net/i },
    { name: "AWS SES / WorkMail", cat: "Mail", src: "mx", re: /inbound-smtp\..*amazonaws\.com/i },
    { name: "Mailgun Inbound", cat: "Mail", src: "mx", re: /mailgun\.org/i },
    { name: "Naver Works", cat: "Mail", src: "mx", re: /worksmobile\.com/i },
    { name: "ImprovMX", cat: "Mail", src: "mx", re: /improvmx\.com/i },
    { name: "ForwardEmail", cat: "Mail", src: "mx", re: /forwardemail\.net/i },
    { name: "Cloudflare DNS", cat: "DNS", src: "ns", re: /\.ns\.cloudflare\.com$/i },
    { name: "AWS Route 53", cat: "DNS", src: "ns", re: /awsdns-\d+\./i },
    { name: "Google Cloud DNS", cat: "DNS", src: "ns", re: /(ns-cloud-|googledomains\.com)/i },
    { name: "Vercel", cat: "DNS", src: "ns+txt", re: /(vercel-dns\.com|vc-domain-verify=)/i },
    { name: "Netlify", cat: "DNS", src: "ns+txt", re: /(netlify\.com|netlify-verification)/i },
    { name: "NS1 / IBM DNS", cat: "DNS", src: "ns", re: /nsone\.net/i },
    { name: "Akamai EdgeDNS", cat: "DNS", src: "ns", re: /akam\.net/i },
    { name: "Azure DNS", cat: "DNS", src: "ns", re: /azure-dns\./i },
    { name: "DigitalOcean DNS", cat: "DNS", src: "ns", re: /digitalocean\.com/i },
    { name: "GoDaddy DNS", cat: "DNS", src: "ns", re: /domaincontrol\.com/i },
    { name: "Namecheap DNS", cat: "DNS", src: "ns", re: /registrar-servers\.com/i },
    { name: "Shopify", cat: "Cloud", src: "txt+ns", re: /(shopify-verification|myshopify\.com)/i },
    { name: "Amazon SES", cat: "Send", src: "txt", re: /amazonses\.com/i },
    { name: "SendGrid", cat: "Send", src: "txt", re: /sendgrid\.net/i },
    { name: "Mailgun", cat: "Send", src: "txt", re: /mailgun\.org/i },
    { name: "Postmark", cat: "Send", src: "txt", re: /(mtasv\.net|postmarkapp\.com)/i },
    { name: "Brevo", cat: "Send", src: "txt", re: /(sendinblue\.com|brevo\.com|brevo-code)/i },
    { name: "Klaviyo", cat: "Send", src: "txt", re: /(klaviyo|klaviyomail\.com)/i },
    { name: "Mailchimp", cat: "Send", src: "txt", re: /(mcsv\.net|mandrillapp\.com)/i },
    { name: "Customer.io", cat: "Send", src: "txt", re: /(customeriomail\.com|customer\.io)/i },
    { name: "SparkPost", cat: "Send", src: "txt", re: /sparkpostmail\.com/i },
    { name: "Mailjet", cat: "Send", src: "txt", re: /spf\.mailjet\.com/i },
    { name: "Zendesk", cat: "Send", src: "txt", re: /mail\.zendesk\.com/i },
    { name: "Intercom", cat: "Send", src: "txt", re: /intercom/i },
    { name: "Greenhouse ATS", cat: "SaaS", src: "txt", re: /greenhouse-outbound-mail|greenhouse\.io/i },
    { name: "Qualtrics", cat: "SaaS", src: "txt", re: /qualtrics\.com/i },
    { name: "HubSpot", cat: "CRM", src: "txt", re: /(hubspot|hs-domain-verification)/i },
    { name: "Salesforce", cat: "CRM", src: "txt", re: /(_spf\.salesforce\.com|pardot|^00D[a-zA-Z0-9]{12,15}=)/i },
    { name: "Stripe", cat: "Payments", src: "txt", re: /(stripe-verification=|spf1\.stripe\.com)/i },
    { name: "Atlassian", cat: "SaaS", src: "txt", re: /atlassian-domain-verification=/i },
    { name: "Slack", cat: "SaaS", src: "txt", re: /slack-(domain-)?verification/i },
    { name: "Notion", cat: "SaaS", src: "txt", re: /notion-domain-verification=/i },
    { name: "Figma", cat: "SaaS", src: "txt", re: /figma-domain-verification=/i },
    { name: "OpenAI", cat: "AI", src: "txt", re: /openai-domain-verification=/i },
    { name: "Anthropic", cat: "AI", src: "txt", re: /anthropic-domain-verification/i },
    { name: "Cursor", cat: "AI", src: "txt", re: /cursor-domain-verification/i },
    { name: "GitHub", cat: "Dev", src: "txt", re: /(github-domain-verification|_github-challenge)/i },
    { name: "Zoom", cat: "SaaS", src: "txt", re: /(ZOOM_verify_|zoom-domain-verification)/i },
    { name: "Microsoft Entra / 365", cat: "Cloud", src: "txt", re: /^MS=ms\d+/i },
    { name: "Apple Business", cat: "Cloud", src: "txt", re: /apple-domain-verification=/i },
    { name: "Google Search Console", cat: "SEO", src: "txt", re: /google-site-verification=/i },
    { name: "Meta / Facebook", cat: "Ads", src: "txt", re: /facebook-domain-verification=/i },
    { name: "TikTok Ads", cat: "Ads", src: "txt", re: /tiktok-developers-site-verification=/i },
    { name: "Adobe", cat: "SaaS", src: "txt", re: /adobe-idp-site-verification=/i },
    { name: "DocuSign", cat: "SaaS", src: "txt", re: /^docusign=/i },
    { name: "Miro", cat: "SaaS", src: "txt", re: /miro-verification=/i },
    { name: "Dropbox", cat: "SaaS", src: "txt", re: /dropbox-domain-verification=/i },
    { name: "1Password", cat: "Security", src: "txt", re: /1password/i },
    { name: "Have I Been Pwned", cat: "Security", src: "txt", re: /have-i-been-pwned-verification=/i },
    { name: "Statuspage", cat: "Dev", src: "txt", re: /status-page-domain-verification=/i },
  ];

  function detectStack(mxList, nsList, txtList) {
    const mxStrs = mxList.map(function (m) { return m.host; });
    const found = [];
    const seen = new Set();
    for (const rule of STACK_RULES) {
      if (seen.has(rule.name)) continue;
      let pool = [];
      if (rule.src.includes("mx")) pool = pool.concat(mxStrs.map(function (v) { return "MX: " + v; }));
      if (rule.src.includes("ns")) pool = pool.concat(nsList.map(function (v) { return "NS: " + v; }));
      if (rule.src.includes("txt")) pool = pool.concat(txtList.map(function (v) { return "TXT: " + v; }));
      const match = pool.find(function (line) { return rule.re.test(line.replace(/^[A-Z]+:\s*/, "")); });
      if (match) {
        seen.add(rule.name);
        found.push({ name: rule.name, cat: rule.cat, evidence: match.slice(0, 120) });
      }
    }
    return found;
  }

  function scoreDiagnostic(target, dnsStatus, aList, mxList, spf, dmarc, rdap) {
    const checks = [];
    const flags = [];
    let score = 0;

    if (dnsStatus === 3) {
      checks.push({ label: "Domain does not exist (NXDOMAIN)", status: "bad", pts: "0 / 10" });
      return { score: 0, grade: "Invalid Domain (NXDOMAIN)", tone: "bad", checks: checks, flags: flags };
    }
    if (aList.length || mxList.length) {
      score += 10;
      checks.push({ label: "DNS resolves (" + aList.length + " A, " + mxList.length + " MX)", status: "good", pts: "+10" });
    } else {
      checks.push({ label: "No A or MX records returned", status: "bad", pts: "0 / 10" });
    }
    const isNullMx = mxList.length === 1 && (mxList[0].host === "" || mxList[0].host === ".");
    if (mxList.length && !isNullMx) {
      score += 35;
      checks.push({ label: "Valid MX records (" + mxList.length + " server" + (mxList.length > 1 ? "s" : "") + ")", status: "good", pts: "+35" });
    } else if (isNullMx) {
      checks.push({ label: "Null MX (RFC 7505) rejects inbound mail", status: "bad", pts: "0 / 35" });
    } else {
      checks.push({ label: "No MX records found", status: "bad", pts: "0 / 35" });
    }
    if (spf.present) {
      if (spf.qualifier === "-all") {
        score += 25;
        checks.push({ label: "SPF hard-fail (-all)" + (spf.lookupCount > 10 ? " · >10 lookups" : ""), status: spf.lookupCount > 10 ? "warn" : "good", pts: "+25" });
      } else if (spf.qualifier === "~all") {
        score += 20;
        checks.push({ label: "SPF soft-fail (~all)", status: "good", pts: "+20" });
      } else if (spf.qualifier === "?all" || spf.qualifier === "redirect") {
        score += 12;
        checks.push({ label: "SPF present (" + spf.qualifier + ")", status: "warn", pts: "+12" });
      } else {
        score += 5;
        checks.push({ label: "SPF permissive (" + spf.qualifier + ")", status: "warn", pts: "+5" });
      }
      if (spf.multiple) {
        score -= 5;
        checks.push({ label: "Multiple SPF records (RFC 7208 PermError risk)", status: "bad", pts: "-5" });
      }
    } else {
      checks.push({ label: "Missing SPF TXT record", status: "bad", pts: "0 / 25" });
    }
    if (dmarc.present) {
      if (dmarc.policy === "reject") {
        score += 25;
        checks.push({ label: "DMARC enforced (p=reject)", status: "good", pts: "+25" });
      } else if (dmarc.policy === "quarantine") {
        score += 18;
        checks.push({ label: "DMARC quarantine (p=quarantine)", status: "good", pts: "+18" });
      } else {
        score += 10;
        checks.push({ label: "DMARC monitoring only (p=" + dmarc.policy + ")", status: "warn", pts: "+10" });
      }
    } else {
      checks.push({ label: "Missing _dmarc TXT policy", status: "bad", pts: "0 / 25" });
    }
    if (rdap.available && rdap.ageYears !== null) {
      if (rdap.ageYears >= 1) {
        score += 5;
        checks.push({ label: "Established domain age (" + rdap.ageYears.toFixed(1) + " yrs)", status: "good", pts: "+5" });
      } else {
        score += 2;
        checks.push({ label: "Young domain (<1 yr old)", status: "warn", pts: "+2" });
      }
    } else {
      score += 3;
      checks.push({ label: "RDAP age unavailable for TLD (neutral)", status: "warn", pts: "+3" });
    }
    if (target.mode === "email") {
      if (DISPOSABLE_DOMAINS.has(target.domain)) {
        score -= 40;
        flags.push({ text: "Disposable domain", tone: "bad" });
        checks.push({ label: "Disposable email provider detected", status: "bad", pts: "-40" });
      } else if (FREE_DOMAINS.has(target.domain)) {
        score -= 10;
        flags.push({ text: "Free webmail", tone: "warn" });
        checks.push({ label: "Consumer webmail domain", status: "warn", pts: "-10" });
      } else {
        flags.push({ text: "Corporate domain", tone: "good" });
      }
      if (ROLE_PREFIXES.has(target.local)) {
        score -= 10;
        flags.push({ text: "Role inbox (" + target.local + "@)", tone: "warn" });
        checks.push({ label: "Shared role inbox (" + target.local + "@)", status: "warn", pts: "-10" });
      } else if (EXEC_ROLE_PREFIXES.has(target.local)) {
        score -= 5;
        flags.push({ text: "Executive alias (" + target.local + "@)", tone: "warn" });
        checks.push({ label: "Generic executive alias (" + target.local + "@)", status: "warn", pts: "-5" });
      } else {
        flags.push({ text: "Personal mailbox syntax", tone: "good" });
      }
    }

    score = Math.max(0, Math.min(100, Math.round(score)));
    let grade = "High Risk / Poor Deliverability";
    let tone = "bad";
    if (score >= 80) { grade = "Strong Deliverability & Posture"; tone = "good"; }
    else if (score >= 55) { grade = "Moderate / Needs Review"; tone = "warn"; }
    return { score: score, grade: grade, tone: tone, checks: checks, flags: flags };
  }

  const diagForm = document.getElementById("diag-form");
  const diagInput = document.getElementById("diag-input");
  const diagSubmit = document.getElementById("diag-submit");
  const diagShare = document.getElementById("diag-share");
  const diagStatus = document.getElementById("diag-status");
  const diagError = document.getElementById("diag-error");
  const diagResults = document.getElementById("diag-results");
  const rawPre = document.getElementById("raw-json-pre");
  const toggleRawBtn = document.getElementById("toggle-raw-json");
  const copyRawBtn = document.getElementById("copy-raw-json");
  let lastDiagPayload = null;
  let lastDiagTarget = null;

  function renderDiagnostic(parsed, scoring, stack, mxList, spf, dmarc, nsList, aList, rdap, txtList) {
    const scoreVal = document.getElementById("score-val");
    const scoreBar = document.getElementById("score-bar");
    scoreVal.textContent = String(scoring.score);
    scoreVal.className = "score-num " + scoring.tone;
    scoreBar.className = "score-bar-fill " + scoring.tone;
    scoreBar.style.width = scoring.score + "%";
    document.getElementById("score-grade").textContent = scoring.grade;
    document.getElementById("score-target").textContent = parsed.mode === "email"
      ? parsed.email + " (" + parsed.domain + ")"
      : parsed.domain;

    document.getElementById("email-flags").innerHTML = scoring.flags.map(function (f) {
      return '<span class="badge badge-' + esc(f.tone) + '">' + esc(f.text) + "</span>";
    }).join("");

    document.getElementById("score-breakdown").innerHTML = scoring.checks.map(function (c) {
      const sym = c.status === "good" ? "OK" : (c.status === "warn" ? "!" : "X");
      return '<li class="check-item"><span class="ci-left"><span class="ci-mark ' + esc(c.status) + '">' +
        sym + "</span><span>" + esc(c.label) + '</span></span><span class="ci-pts">' + esc(c.pts) + "</span></li>";
    }).join("");

    const stackEl = document.getElementById("stack-badges");
    if (stack.length) {
      stackEl.innerHTML = stack.map(function (s) {
        const cls = s.cat === "Mail" ? "mail" : (s.cat === "Send" ? "send" : "");
        return '<span class="stack-badge" title="' + esc(s.evidence) + '"><span class="stack-cat ' + cls + '">' +
          esc(s.cat) + "</span>" + esc(s.name) + "</span>";
      }).join("");
    } else {
      stackEl.innerHTML = '<span class="muted">No known SaaS or cloud fingerprints exposed in public DNS records.</span>';
    }

    const rdapEl = document.getElementById("rdap-content");
    if (rdap.available) {
      const ageStr = rdap.ageYears !== null ? rdap.ageYears.toFixed(1) + " years" : "n/a";
      rdapEl.innerHTML =
        '<div class="kv"><div class="kv-k">Registrar</div><div class="kv-v">' + esc(rdap.registrar) + "</div></div>" +
        '<div class="kv"><div class="kv-k">Domain Age</div><div class="kv-v">' + esc(ageStr) + "</div></div>" +
        '<div class="kv"><div class="kv-k">Registered</div><div class="kv-v">' + esc(rdap.created) + "</div></div>" +
        '<div class="kv"><div class="kv-k">Expires</div><div class="kv-v">' + esc(rdap.expires) + "</div></div>";
    } else {
      rdapEl.innerHTML = '<div class="kv"><div class="kv-k">RDAP Status</div><div class="kv-v muted">' + esc(rdap.reason) + "</div></div>";
    }

    const mxHtml = mxList.length
      ? '<ul class="rec-list">' + mxList.map(function (m) { return "<li>[" + esc(m.priority) + "] " + esc(m.host || ".") + "</li>"; }).join("") + "</ul>"
      : '<p class="muted">None</p>';
    const spfHtml = spf.present
      ? '<p class="rec-mono">' + esc(spf.record) + '</p><p class="rec-sub">Qualifier: <code>' + esc(spf.qualifier) + "</code> · Lookups: <code>" + esc(spf.lookupCount) + " / 10</code></p>"
      : '<p class="muted">No SPF record found</p>';
    const dmarcHtml = dmarc.present
      ? '<p class="rec-mono">' + esc(dmarc.record) + '</p><p class="rec-sub">Policy: <code>p=' + esc(dmarc.policy) + "</code>" +
        (dmarc.subdomainPolicy ? " · Subdomains: <code>sp=" + esc(dmarc.subdomainPolicy) + "</code>" : "") +
        " · Enforcement: <code>pct=" + esc(dmarc.pct) + "%</code></p>"
      : '<p class="muted">No _dmarc record found</p>';
    const nsHtml = nsList.length
      ? '<ul class="rec-list">' + nsList.map(function (n) { return "<li>" + esc(n) + "</li>"; }).join("") + "</ul>"
      : '<p class="muted">None</p>';
    const aHtml = aList.length
      ? '<ul class="rec-list">' + aList.map(function (ip) { return "<li>" + esc(ip) + "</li>"; }).join("") + "</ul>"
      : '<p class="muted">None</p>';
    const txtHtml = txtList.length
      ? '<ul class="rec-list">' + txtList.map(function (t) { return "<li>" + esc(t) + "</li>"; }).join("") + "</ul>"
      : '<p class="muted">None</p>';

    document.getElementById("dns-records").innerHTML =
      '<details class="rec-box" open><summary>MX Records (' + mxList.length + ")</summary>" + mxHtml + "</details>" +
      '<details class="rec-box" open><summary>SPF Policy (' + esc(spf.qualifier) + ")</summary>" + spfHtml + "</details>" +
      '<details class="rec-box" open><summary>DMARC Policy (' + esc(dmarc.policy) + ")</summary>" + dmarcHtml + "</details>" +
      '<details class="rec-box"><summary>NS (' + nsList.length + ") &amp; A (" + aList.length + ") Records</summary>" + nsHtml + aHtml + "</details>" +
      '<details class="rec-box"><summary>All TXT Records (' + txtList.length + ")</summary>" + txtHtml + "</details>";

    rawPre.textContent = JSON.stringify(lastDiagPayload, null, 2);
  }

  async function runDiagnostic(rawInput) {
    if (!diagResults) return;
    const parsed = parseTarget(rawInput);
    if (parsed.error) {
      diagError.textContent = parsed.error;
      diagError.classList.remove("hidden");
      diagStatus.textContent = "";
      return;
    }
    diagError.classList.add("hidden");
    diagSubmit.disabled = true;
    diagStatus.innerHTML = 'Querying live DNS (MX, TXT, NS, A, _dmarc) and RDAP for <code>' + esc(parsed.domain) + "</code>...";
    const t0 = performance.now();
    try {
      const [mxRes, txtRes, nsRes, aRes, dmarcRes, rdapRes] = await Promise.all([
        queryDoH(parsed.domain, "MX"),
        queryDoH(parsed.domain, "TXT"),
        queryDoH(parsed.domain, "NS"),
        queryDoH(parsed.domain, "A"),
        queryDoH("_dmarc." + parsed.domain, "TXT"),
        queryRdap(parsed.domain),
      ]);
      const elapsed = Math.round(performance.now() - t0);
      const mxList = parseMxRecords(mxRes.data.Answer);
      const txtList = (txtRes.data.Answer || []).filter(function (a) { return a && (a.type === 16 || a.type === "TXT"); }).map(function (a) { return unquoteTxt(a.data); });
      const dmarcTxtList = (dmarcRes.data.Answer || []).filter(function (a) { return a && (a.type === 16 || a.type === "TXT"); }).map(function (a) { return unquoteTxt(a.data); });
      const nsList = (nsRes.data.Answer || []).filter(function (a) { return a && (a.type === 2 || a.type === "NS"); }).map(function (a) { return String(a.data || "").toLowerCase().replace(/\.$/, ""); });
      const aList = (aRes.data.Answer || []).filter(function (a) { return a && (a.type === 1 || a.type === "A"); }).map(function (a) { return String(a.data || ""); });
      const spf = parseSpf(txtList);
      const dmarc = parseDmarc(dmarcTxtList);
      const rdap = extractRdapSummary(rdapRes);
      const stack = detectStack(mxList, nsList, txtList);
      const scoring = scoreDiagnostic(parsed, aRes.data.Status, aList, mxList, spf, dmarc, rdap);

      lastDiagTarget = parsed;
      lastDiagPayload = {
        checked_at: new Date().toISOString(), elapsed_ms: elapsed, resolver: mxRes.resolver,
        target: parsed, score: scoring.score, grade: scoring.grade, email_flags: scoring.flags,
        detected_stack: stack, mx: mxList, spf: spf, dmarc: dmarc, ns: nsList, a: aList,
        rdap: rdap, raw_txt_count: txtList.length,
      };
      renderDiagnostic(parsed, scoring, stack, mxList, spf, dmarc, nsList, aList, rdap, txtList);
      diagStatus.innerHTML = '<span class="badge badge-good">Completed</span> <span class="num">' + elapsed + "ms</span> via <code>" + esc(mxRes.resolver) + "</code>" + (rdap.available ? " + <code>rdap.org</code>" : "");
      diagResults.classList.remove("hidden");
    } catch (err) {
      diagError.textContent = "Live DNS query failed: " + (err && err.message ? err.message : String(err));
      diagError.classList.remove("hidden");
      diagStatus.textContent = "";
    } finally {
      diagSubmit.disabled = false;
    }
  }

  if (diagForm) {
    diagForm.addEventListener("submit", function (e) { e.preventDefault(); runDiagnostic(diagInput.value); });
    document.querySelectorAll(".example-btn[data-example]").forEach(function (btn) {
      btn.addEventListener("click", function () { diagInput.value = btn.getAttribute("data-example"); runDiagnostic(diagInput.value); });
    });
  }
  if (toggleRawBtn && rawPre) {
    toggleRawBtn.addEventListener("click", function () {
      const hidden = rawPre.classList.toggle("hidden");
      toggleRawBtn.textContent = hidden ? "Show Raw DNS/RDAP JSON" : "Hide Raw DNS/RDAP JSON";
    });
  }
  if (copyRawBtn) {
    copyRawBtn.addEventListener("click", function () {
      if (lastDiagPayload) copyText(JSON.stringify(lastDiagPayload, null, 2), copyRawBtn, "Copy JSON");
    });
  }
  if (diagShare) {
    diagShare.addEventListener("click", function () {
      const q = (diagInput && diagInput.value ? diagInput.value.trim() : "apify.com");
      const u = new URL(window.location.href);
      u.searchParams.set("q", q);
      u.hash = "diagnostic";
      copyText(u.toString(), diagShare, "Copy Share Link");
    });
  }
"""

_RULES_START = DIAG_JS.index("const STACK_RULES = [")
# The diagnostic page shows this as its signature count, so the number follows the rule list.
STACK_RULE_COUNT = len(re.findall(r'\{\s*name:\s*"', DIAG_JS[_RULES_START:DIAG_JS.index("];", _RULES_START)]))
