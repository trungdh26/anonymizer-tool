from utils import *

# Test đọc file
content = read_file("data/input.txt")
print(content)

# Test đọc keywords
keywords = load_keywords()
print(keywords)

# Test thêm keyword
add_keywords(kw_file_path, keywords, "sdt")
print(load_keywords())

# Test xóa keyword
remove_keywords(kw_file_path, keywords, "sdt")
print(load_keywords())

# Thoát
exit()