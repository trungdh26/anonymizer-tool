print("=" * 50)
print("🔒 TOOL CHE GIẤU DỮ LIỆU")
print("=" * 50)
print()

# Kiểm tra đọc file keywords
try:
    with open('data/keywords.txt', 'r', encoding='utf-8') as f:
        keywords = f.readlines()
    print("✅ Đọc file thành công!")
    print(f"📝 Danh sách từ khóa:")
    for kw in keywords:
        print(f"   - {kw.strip()}")
except FileNotFoundError:
    print("❌ Chưa tìm thấy file keywords.txt")
    print("Đang tạo file mới...")
    with open('data/keywords.txt', 'w', encoding='utf-8') as f:
        f.write("account\npassword\nemail")
    print("✅ Đã tạo file keywords.txt")

print()
print("=" * 50)
print("🎉 Môi trường đã sẵn sàng!")
print("=" * 50)