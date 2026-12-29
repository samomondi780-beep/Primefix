from pathlib import Path

FIREBASE_CONFIG = """
const firebaseConfig = {
  apiKey: "AIzaSyC5a2mavXR8DAzNeBlx8ueSHDNNSITpMc8",
  authDomain: "primefix-2bb17.firebaseapp.com",
  projectId: "primefix-2bb17",
  storageBucket: "primefix-2bb17.firebasestorage.app",
  messagingSenderId: "439225534897",
  appId: "1:439225534897:web:76d6b0307e1b00dd221590"
};
""".strip()

ADMIN_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PrimeFix Admin — Bookings</title>
  <style>
    body { font-family: system-ui, sans-serif; background: #0d1117; color: #e6edf3; margin: 0; padding: 20px; }
    .card { max-width: 960px; margin: 0 auto; background: #161b22; border: 1px solid #30363d; border-radius: 12px; padding: 20px; }
    input, select, button { padding: 10px 12px; border-radius: 8px; border: 1px solid #30363d; background: #0d1117; color: #e6edf3; }
    button { background: #238636; border-color: #2ea043; font-weight: 600; cursor: pointer; }
    .row { display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 14px; }
    table { width: 100%; border-collapse: collapse; margin-top: 14px; }
    th, td { text-align: left; padding: 10px; border-bottom: 1px solid #30363d; font-size: 14px; }
    .muted { color: #8b949e; font-size: 13px; }
    .hidden { display: none; }
  </style>
</head>
<body>
  <div class="card">
    <h2>PrimeFix Admin Dashboard</h2>
    <p class="muted">Asego–Videya, Homa Bay • M-Pesa Deposits: 0724744210 (Mary Odira)</p>

    <div id="login-box" class="row">
      <input id="email" type="email" value="samomondi780@gmail.com" placeholder="Admin email" />
      <input id="password" type="password" placeholder="Password" />
      <button id="login-btn" type="button">Sign In</button>
    </div>

    <div id="dash-box" class="hidden">
      <div class="row">
        <span id="admin-status" class="muted"></span>
        <button id="logout-btn" type="button">Sign Out</button>
      </div>
      <table>
        <thead>
          <tr>
            <th>Customer</th>
            <th>Device / Issue</th>
            <th>M-Pesa Ref</th>
            <th>Status</th>
            <th>Update</th>
          </tr>
        </thead>
        <tbody id="bookings-body"></tbody>
      </table>
    </div>
  </div>

  <script type="module">
    import { initializeApp } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js";
    import { getAuth, signInWithEmailAndPassword, signOut, onAuthStateChanged } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js";
    import { getFirestore, collection, query, orderBy, onSnapshot, doc, updateDoc } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js";

    __FIREBASE_CONFIG__

    const app = initializeApp(firebaseConfig);
    const auth = getAuth(app);
    const db = getFirestore(app);

    const loginBox = document.getElementById("login-box");
    const dashBox = document.getElementById("dash-box");
    const statusEl = document.getElementById("admin-status");
    const tbody = document.getElementById("bookings-body");
    let unsubscribe = null;

    document.getElementById("login-btn").addEventListener("click", async () => {
      const email = document.getElementById("email").value.trim();
      const password = document.getElementById("password").value;
      try {
        await signInWithEmailAndPassword(auth, email, password);
      } catch (err) {
        alert("Sign-in failed: " + err.message);
      }
    });

    document.getElementById("logout-btn").addEventListener("click", () => signOut(auth));

    onAuthStateChanged(auth, (user) => {
      if (unsubscribe) { unsubscribe(); unsubscribe = null; }
      if (user && user.email === "samomondi780@gmail.com") {
        loginBox.classList.add("hidden");
        dashBox.classList.remove("hidden");
        statusEl.textContent = "Signed in as " + user.email;
        const q = query(collection(db, "bookings"), orderBy("createdAt", "desc"));
        unsubscribe = onSnapshot(q, (snap) => {
          tbody.innerHTML = "";
          snap.forEach((d) => {
            const data = d.data();
            const tr = document.createElement("tr");
            tr.innerHTML = `
              <td>${data.name || ""}<br><span class="muted">${data.phone || ""}</span></td>
              <td>${data.device || ""} — ${data.issue || ""}</td>
              <td>${data.mpesaRef || "Pending"}</td>
              <td>${data.status || "Pending"}</td>
              <td>
                <select data-id="${d.id}">
                  <option ${data.status === "Pending" ? "selected" : ""}>Pending</option>
                  <option ${data.status === "Deposit Verified" ? "selected" : ""}>Deposit Verified</option>
                  <option ${data.status === "In Repair" ? "selected" : ""}>In Repair</option>
                  <option ${data.status === "Ready" ? "selected" : ""}>Ready</option>
                </select>
              </td>
            `;
            tr.querySelector("select").addEventListener("change", async (e) => {
              await updateDoc(doc(db, "bookings", d.id), { status: e.target.value });
            });
            tbody.appendChild(tr);
          });
        });
      } else {
        dashBox.classList.add("hidden");
        loginBox.classList.remove("hidden");
      }
    });
  </script>
</body>
</html>
""".replace("__FIREBASE_CONFIG__", FIREBASE_CONFIG)

Path("admin.html").write_text(ADMIN_HTML, encoding="utf-8")

index_path = Path("index.html")
if index_path.exists():
    html = index_path.read_text(encoding="utf-8")
    marker = "<!-- PRIMEFIX_FIREBASE_CONFIG -->"
    snippet = f"{marker}\n<script type=\"module\">\n{FIREBASE_CONFIG}\n</script>"
    if marker in html:
        html = html.replace(marker, snippet)
    elif "</body>" in html:
        html = html.replace("</body>", f"{snippet}\n</body>")
    index_path.write_text(html, encoding="utf-8")
    print("Updated index.html")
else:
    print("Warning: index.html not found in ~/primefix")

print("Wrote admin.html")
