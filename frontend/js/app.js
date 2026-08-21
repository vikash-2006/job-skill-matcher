// frontend/js/app.js
// Complete frontend logic: auth, resume upload, analysis, dashboard
// ─────────────────────────────────────────────────────────────

const API = "http://localhost:8000";   // ← change if your backend runs elsewhere

// ════════════════════════════════════════════════════════════════
// STATE
// ════════════════════════════════════════════════════════════════
const state = {
  token:          null,
  user:           null,
  selectedRoleId: null,
  lastResult:     null,
};

// ════════════════════════════════════════════════════════════════
// UTILS
// ════════════════════════════════════════════════════════════════

/** Generic fetch wrapper that adds JWT and handles errors. */
async function apiFetch(path, options = {}) {
  const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
  if (state.token) headers["Authorization"] = `Bearer ${state.token}`;

  const res = await fetch(API + path, { ...options, headers });
  if (res.status === 204) return null;                    // no-content (DELETE)
  const data = await res.json();
  if (!res.ok) throw new Error(data.detail || "Request failed");
  return data;
}

/** Show a toast notification. */
function toast(msg, type = "success") {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.className   = `show ${type}`;
  setTimeout(() => { el.className = ""; }, 3500);
}

/** Navigate between pages. */
function navigate(pageId) {
  document.querySelectorAll(".page").forEach(p => p.classList.remove("active"));
  document.querySelectorAll(".nav-links a").forEach(a => {
    a.classList.toggle("active", a.dataset.page === pageId);
  });
  const target = document.getElementById(pageId);
  if (target) { target.classList.add("active"); window.scrollTo(0, 0); }
}

/** Persist auth state in sessionStorage. */
function saveAuth(token, user) {
  state.token = token;
  state.user  = user;
  sessionStorage.setItem("jsm_token", token);
  sessionStorage.setItem("jsm_user",  JSON.stringify(user));
}
function loadAuth() {
  state.token = sessionStorage.getItem("jsm_token");
  const raw   = sessionStorage.getItem("jsm_user");
  state.user  = raw ? JSON.parse(raw) : null;
}
function clearAuth() {
  state.token = null;
  state.user  = null;
  sessionStorage.removeItem("jsm_token");
  sessionStorage.removeItem("jsm_user");
}

// ════════════════════════════════════════════════════════════════
// AUTH
// ════════════════════════════════════════════════════════════════

async function register() {
  const name     = document.getElementById("reg-name").value.trim();
  const email    = document.getElementById("reg-email").value.trim();
  const password = document.getElementById("reg-password").value;

  if (!name || !email || !password) return toast("Fill in all fields.", "error");

  try {
    const user  = await apiFetch("/auth/register", {
      method: "POST",
      body:   JSON.stringify({ name, email, password }),
    });
    // Auto-login after register
    await loginWithCredentials(email);
  } catch (err) {
    toast(err.message, "error");
  }
}

async function loginWithCredentials(email) {
  const res  = await fetch(API + "/auth/login", {
    method:  "POST",
    headers: { "Content-Type": "application/json" },
    body:    JSON.stringify({ email }),
  });
  const data = await res.json();
  if (!res.ok) throw new Error(data.detail || "Login failed");

  const user = await apiFetch("/auth/me", {
    headers: { Authorization: `Bearer ${data.access_token}` },
  });
  saveAuth(data.access_token, user);
  onLoginSuccess();
}

async function login() {
  const email    = document.getElementById("login-email").value.trim();
  if (!email) return toast("Enter your email.", "error");

  try {
    await loginWithCredentials(email);
  } catch (err) {
    toast(err.message, "error");
  }
}

function logout() {
  clearAuth();
  showNavForGuest();
  navigate("page-auth");
  toast("Logged out.");
}

function onLoginSuccess() {
  showNavForUser();
  navigate("page-dashboard");
  loadDashboard();
  toast(`Welcome, ${state.user.name}! 🎉`);
}

function showNavForUser() {
  document.getElementById("nav-auth").style.display    = "none";
  document.getElementById("nav-app").style.display     = "flex";
  document.getElementById("nav-username").textContent  = state.user?.name || "";
}
function showNavForGuest() {
  document.getElementById("nav-auth").style.display = "flex";
  document.getElementById("nav-app").style.display  = "none";
}

// ════════════════════════════════════════════════════════════════
// DASHBOARD
// ════════════════════════════════════════════════════════════════

async function loadDashboard() {
  try {
    const [results, skills] = await Promise.all([
      apiFetch("/results"),
      apiFetch("/resume/skills"),
    ]);

    // Stat cards
    document.getElementById("stat-skills").textContent   = skills.length;
    document.getElementById("stat-analyses").textContent = results.length;

    const bestScore = results.length
      ? Math.max(...results.map(r => r.fit_score)).toFixed(1)
      : "—";
    document.getElementById("stat-best").textContent = bestScore + (results.length ? "%" : "");

    // Recent analyses table
    renderHistoryTable(results.slice(0, 5));

  } catch (err) {
    toast("Could not load dashboard data.", "error");
  }
}

function renderHistoryTable(results) {
  const tbody = document.getElementById("history-body");
  if (!results.length) {
    tbody.innerHTML = `<tr><td colspan="4" style="text-align:center;color:var(--text-muted);padding:32px;">No analyses yet. Head to Analyze!</td></tr>`;
    return;
  }

  tbody.innerHTML = results.map(r => `
    <tr>
      <td>${r.job_role_title}</td>
      <td>
        <div style="display:flex;align-items:center;gap:10px;">
          <div class="progress-bar" style="width:120px;flex-shrink:0;">
            <div class="progress-fill" style="width:${r.fit_score}%"></div>
          </div>
          <span style="font-weight:700;color:${scoreColor(r.fit_score)}">${r.fit_score.toFixed(1)}%</span>
        </div>
      </td>
      <td><span class="tag tag-red">${r.missing_count} missing</span></td>
      <td style="color:var(--text-muted);font-size:0.82rem;">${new Date(r.analyzed_at).toLocaleDateString()}</td>
    </tr>
  `).join("");
}

function scoreColor(score) {
  if (score >= 70) return "var(--green)";
  if (score >= 40) return "var(--amber)";
  return "var(--red)";
}

// ════════════════════════════════════════════════════════════════
// RESUME UPLOAD
// ════════════════════════════════════════════════════════════════

async function uploadResumeText() {
  const text = document.getElementById("resume-text").value.trim();
  if (!text) return toast("Paste your resume text first.", "error");

  const btn = document.getElementById("btn-upload-text");
  btn.disabled    = true;
  btn.innerHTML   = '<span class="spinner"></span> Analysing…';

  try {
    const profile = await apiFetch("/resume/upload-text", {
      method: "POST",
      body:   JSON.stringify({ resume_text: text }),
    });
    renderExtractedSkills(profile.parsed_skills || []);
    toast(`Extracted ${(profile.parsed_skills || []).length} skills from your resume.`);
  } catch (err) {
    toast(err.message, "error");
  } finally {
    btn.disabled  = false;
    btn.innerHTML = "Extract Skills";
  }
}

async function uploadResumeFile() {
  const input = document.getElementById("resume-file");
  if (!input.files.length) return toast("Select a file first.", "error");

  const formData = new FormData();
  formData.append("file", input.files[0]);

  const btn = document.getElementById("btn-upload-file");
  btn.disabled  = true;
  btn.innerHTML = '<span class="spinner"></span> Uploading…';

  try {
    const res = await fetch(API + "/resume/upload-file", {
      method:  "POST",
      headers: { Authorization: `Bearer ${state.token}` },
      body:    formData,
    });
    const profile = await res.json();
    if (!res.ok) throw new Error(profile.detail);

    renderExtractedSkills(profile.parsed_skills || []);
    toast(`Extracted ${(profile.parsed_skills || []).length} skills from file.`);
  } catch (err) {
    toast(err.message, "error");
  } finally {
    btn.disabled  = false;
    btn.innerHTML = "Upload File";
  }
}

function renderExtractedSkills(skills) {
  const el = document.getElementById("extracted-skills");
  if (!skills.length) {
    el.innerHTML = `<p style="color:var(--text-muted)">No skills detected. Try adding more technical detail to your resume.</p>`;
    return;
  }
  el.innerHTML = `
    <p style="color:var(--text-muted);font-size:0.85rem;margin-bottom:10px;">
      ${skills.length} skills detected:
    </p>
    <div class="skill-tags">
      ${skills.map(s => `<span class="tag tag-green">${s}</span>`).join("")}
    </div>`;
}

async function loadCurrentProfile() {
  try {
    const profile = await apiFetch("/resume/profile");
    if (profile?.parsed_skills?.length) {
      renderExtractedSkills(profile.parsed_skills);
      document.getElementById("resume-text").value = profile.resume_text || "";
    }
  } catch (_) {}   // no profile yet – that's fine
}

// ════════════════════════════════════════════════════════════════
// ANALYSE PAGE
// ════════════════════════════════════════════════════════════════

async function loadJobRoles() {
  try {
    const roles   = await apiFetch("/jobs");
    const grid    = document.getElementById("roles-grid");
    grid.innerHTML = roles.map(r => `
      <div class="role-card" data-id="${r.id}" onclick="selectRole(${r.id}, this)">
        <div class="role-category">${r.category || "Role"}</div>
        <div class="role-title">${r.title}</div>
        <div class="role-desc">${r.description || ""}</div>
      </div>
    `).join("");
  } catch (err) {
    toast("Could not load job roles.", "error");
  }
}

function selectRole(id, el) {
  document.querySelectorAll(".role-card").forEach(c => c.classList.remove("selected"));
  el.classList.add("selected");
  state.selectedRoleId = id;
  document.getElementById("btn-analyze").disabled = false;
}

async function runAnalysis() {
  if (!state.selectedRoleId) return toast("Select a job role first.", "error");

  const btn = document.getElementById("btn-analyze");
  btn.disabled  = true;
  btn.innerHTML = '<span class="spinner"></span> Analysing…';

  try {
    const result = await apiFetch("/analyze", {
      method: "POST",
      body:   JSON.stringify({ job_role_id: state.selectedRoleId }),
    });
    state.lastResult = result;
    renderResult(result);
    navigate("page-result");
  } catch (err) {
    toast(err.message, "error");
  } finally {
    btn.disabled  = false;
    btn.innerHTML = "Run Analysis";
  }
}

// ════════════════════════════════════════════════════════════════
// RESULT PAGE
// ════════════════════════════════════════════════════════════════

function renderResult(r) {
  // Header
  document.getElementById("result-title").textContent = `Results for: ${r.job_role_title}`;
  document.getElementById("result-date").textContent  = new Date(r.analyzed_at).toLocaleString();

  // Score ring
  const pct   = r.fit_score;
  const circ  = 2 * Math.PI * 54;
  const dash  = (pct / 100) * circ;
  const color = scoreColor(pct);

  document.getElementById("score-ring-svg").innerHTML = `
    <circle cx="70" cy="70" r="54" fill="none" stroke="var(--bg3)" stroke-width="10"/>
    <circle cx="70" cy="70" r="54" fill="none"
      stroke="${color}" stroke-width="10"
      stroke-dasharray="${dash} ${circ}"
      stroke-linecap="round"/>
  `;
  document.getElementById("score-num").innerHTML =
    `${pct.toFixed(1)}<small>%</small>`;
  document.getElementById("score-num").style.color = color;

  // Matched skills
  const matched = document.getElementById("matched-skills");
  matched.innerHTML = r.matched_skills.length
    ? r.matched_skills.map(s => `<span class="tag tag-green">✓ ${s}</span>`).join("")
    : `<span style="color:var(--text-muted)">No matched skills yet.</span>`;

  // Missing skills
  const missingEl = document.getElementById("missing-skills");
  if (!r.missing_skills.length) {
    missingEl.innerHTML = `<p style="color:var(--green);font-weight:700;">🎉 You have all required skills!</p>`;
    return;
  }

  missingEl.innerHTML = r.missing_skills.map(ms => `
    <div class="missing-item">
      <div class="skill-name">${ms.name}</div>
      <div class="importance ${ms.importance}">${ms.importance.replace(/_/g, " ")}</div>
      ${ms.courses.length ? `
        <div class="course-list">
          ${ms.courses.map(c => `
            <a class="course-link" href="${c.url}" target="_blank" rel="noopener">
              <span class="platform-badge">${c.platform}</span>
              ${c.title}
            </a>
          `).join("")}
        </div>` : ""}
    </div>
  `).join("");
}

// ════════════════════════════════════════════════════════════════
// AUTH PAGE TABS
// ════════════════════════════════════════════════════════════════

function switchAuthTab(tab) {
  document.getElementById("auth-login").style.display    = tab === "login"    ? "block" : "none";
  document.getElementById("auth-register").style.display = tab === "register" ? "block" : "none";
  document.querySelectorAll(".auth-tab").forEach(el => {
    el.classList.toggle("active", el.dataset.tab === tab);
  });
}

// ════════════════════════════════════════════════════════════════
// NAV + PAGE HOOKS
// ════════════════════════════════════════════════════════════════

function initNav() {
  document.querySelectorAll(".nav-links a[data-page]").forEach(a => {
    a.addEventListener("click", e => {
      e.preventDefault();
      const page = a.dataset.page;
      navigate(page);
      if (page === "page-resume")   loadCurrentProfile();
      if (page === "page-analyze")  loadJobRoles();
      if (page === "page-dashboard") loadDashboard();
    });
  });
}

// ════════════════════════════════════════════════════════════════
// BOOT
// ════════════════════════════════════════════════════════════════

document.addEventListener("DOMContentLoaded", () => {
  loadAuth();
  initNav();

  if (state.token && state.user) {
    showNavForUser();
    navigate("page-dashboard");
    loadDashboard();
  } else {
    showNavForGuest();
    navigate("page-auth");
  }
});
