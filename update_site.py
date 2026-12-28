p = "/data/data/com.termux/files/home/primefix/index.html"
html = open(p, "r", encoding="utf-8").read()

# Card image styling
img_css = """
    .card-img {
      width: 100%;
      height: 150px;
      object-fit: cover;
      border-radius: 10px;
      margin-bottom: 12px;
      border: 1px solid var(--border);
    }
"""
if ".card-img" not in html:
    html = html.replace("</style>", img_css + "\n  </style>", 1)

def add_img(title, img_file):
    global html
    marker = f"<h3>{title}</h3>"
    tag = f'<img src="images/{img_file}" alt="{title}" class="card-img" />\n          {marker}'
    if marker in html and f"images/{img_file}" not in html:
        html = html.replace(marker, tag, 1)

add_img("Screen Replacement", "screen.jpg")
add_img("Charging Port Replacement", "charging.jpg")
add_img("Water Damage Service", "water.jpg")
add_img("Forgotten Password Removal", "unlock.jpg")

# Add Battery Replacement card before closing .grid
battery_card = """      <div class="card">
        <div>
          <img src="images/battery.jpg" alt="Battery Replacement" class="card-img" />
          <h3>Battery Replacement</h3>
          <p>Fast, high-capacity battery swaps for weak, draining, or swollen batteries.</p>
        </div>
        <div>
          <div class="price">Confirm by Model</div>
          <button class="card-btn" onclick="selectService('Battery Replacement (Confirm by Model)')">Select Service</button>
        </div>
      </div>
"""
grid_end = "      </div>\n    </div>\n\n    <h2 class=\"section-title\" id=\"book\">"
if "Battery Replacement</h3>" not in html and grid_end in html:
    html = html.replace(grid_end, "      </div>\n" + battery_card + "    </div>\n\n    <h2 class=\"section-title\" id=\"book\">", 1)

# Add Battery Replacement to booking dropdown
opt_target = '<option value="Forgotten Password Removal (KSh 500 - 4,500)">Forgotten Password Removal (KSh 500 – 4,500)</option>'
opt_add = opt_target + '\n            <option value="Battery Replacement (Confirm by Model)">Battery Replacement (Confirm by Model)</option>'
if "Battery Replacement (Confirm by Model)" not in html and opt_target in html:
    html = html.replace(opt_target, opt_add, 1)

open(p, "w", encoding="utf-8").write(html)
print("Updated PrimeFix index.html")
