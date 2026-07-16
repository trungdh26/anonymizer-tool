# test_core.py
from core import *

print("=" * 60)
print("🧪 TEST CHE GIẤU DỮ LIỆU - NGÀY 3")
print("=" * 60)

# === DỮ LIỆU TEST ===
test_text = """
Thông tin cá nhân:
- Họ tên: Nguyễn Văn A
- Email: nguyenvana@gmail.com
- Số điện thoại: 0987654321
- CCCD: 012345678901
- Ngày sinh: 15/07/1990
- Tài khoản ngân hàng: 123456789012
"""

print("\n📝 VĂN BẢN GỐC:")
print("-" * 40)
print(test_text)
print("-" * 40)

# === TEST 1: PHÁT HIỆN DỮ LIỆU ===
print("\n🔍 1. PHÁT HIỆN DỮ LIỆU NHẠY CẢM:")
detected = detect_sensitive_data(test_text)
print(f"✅ Phát hiện {len(detected)} giá trị:")
for value in detected:
    print(f"   - {value}")

# === TEST 2: CHE GIẤU ===
print("\n🔐 2. CHE GIẤU DỮ LIỆU:")
masked, mapping = mask_data(test_text)

print("📤 Văn bản đã che giấu:")
print("-" * 40)
print(masked)
print("-" * 40)

print("\n📋 Mapping (ánh xạ):")
for value, mask in mapping.items():
    print(f"   {value} → {mask}")

# === TEST 3: GIẢI MÃ ===
print("\n🔓 3. GIẢI MÃ DỮ LIỆU:")
restored = unmask_data(masked, mapping)

print("📤 Văn bản đã khôi phục:")
print("-" * 40)
print(restored)
print("-" * 40)

# === KIỂM TRA ===
if restored.strip() == test_text.strip():
    print("\n✅ KẾT QUẢ: CHE GIẤU VÀ GIẢI MÃ THÀNH CÔNG!")
else:
    print("\n❌ KẾT QUẢ: CÓ LỖI XẢY RA!")

print("\n" + "=" * 60)