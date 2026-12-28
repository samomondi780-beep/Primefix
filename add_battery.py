p = "/data/data/com.termux/files/home/primefix/index.html"
html = open(p, "r", encoding="utf-8").read()

battery_card = """      <div class="card">
        <div>
          <img src="images/battery.jpg" alt="Battery Replacement" class="card-img" />
          <h3>Battery Replacement</h3>
          <p>Fast, high-capacity battery swaps for weak, draining, or swollen batteries.</p>
        </div>
        <div>
          <div class="price">KSh 1,500 &ndash; 2,500</div>
          <button class="card-btn" onclick="selectService('Battery Replacement (KSh 1,500 - 2,500)')">Select Service</button>
        </div>
      </div>
"""

# 1. Add card right after Forgotten Password Removal card (or inside .grid before closing)
marker_card = "Select Service</button>\n        </div>\n      </div>\n    </div>"
if "Battery Replacement</h3>" not in html and marker_card in html:
    html = html.replace(marker_card, "Select Service</button>\n        </div>\n      </div>\n" + battery_card + "    </div>", 1)
elif "Battery Replacement</h3>" in html:
    html = html.replace("Confirm by Model", "KSh 1,500 &ndash; 2,500")
    html = html.replace("Battery Replacement (Confirm by Model)", "Battery Replacement (KSh 1,500 - 2,500)")

# 2. Ensure dropdown has the KSh 1,500 - 2,500 option
old_opt = '<option value="Battery Replacement (Confirm by Model)">Battery Replacement (Confirm by Model)</option>'
new_opt = '<option value="Battery Replacement (KSh 1,500 - 2,500)">Battery Replacement (KSh 1,500 &ndash; 2,500)</option>'
if old_opt in html:
    html = html.replace(old_opt, new_opt)
elif "Battery Replacement (KSh 1,500 - 2,500)" not in html:
    anchor = "</select>"
    idx = html.find(anchor)
    if idx != -1:
        html = html[:idx] + "            " + new_opt + "\n          " + html[idx:]

open(p, "w", encoding="utf-8").write(html)
print("Battery Replacement (KSh 1,500 - 2,500) ready!")
