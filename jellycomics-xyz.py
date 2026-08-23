import requests
from pathlib import Path

# ============================================================
# 🔧 CHỈ SỬA 3 DÒNG NÀY
# ============================================================

BASE = "https://img2.mystino.xyz/crush-cua-toi-la-mot-dua-lang-lo/chapter-11"
# ↑ Đổi chapter ở đây

START = 1
# ↑ Ảnh bắt đầu

END = 17
# ↑ Ảnh cuối


# ============================================================
# 🚀 DOWNLOAD
# ============================================================

output = Path("chapter-11")
output.mkdir(exist_ok=True)

for i in range(START, END + 1):

    filename = f"{i:03d}.jpg"
    url = f"{BASE}/{filename}"

    print(f"⬇️ [{i}/{END}] {url}")

    try:
        r = requests.get(url, timeout=30)
        r.raise_for_status()

        (output / filename).write_bytes(r.content)

        print(f"✅ Đã lưu: {filename}")

    except Exception as e:
        print(f"❌ Lỗi {filename}: {e}")

print("🎉 Hoàn tất!")