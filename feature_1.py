username = input("Nhập vào tên tài khoản: ")
video_title = input("Nhập vào tiêu đề video: ")
video_description = input("Nhập vào mô tả video: ")
hashtags = input("Nhập vào danh sách hashtag. Lưu ý, mỗi hashtag cách nhau bởi dấu \",\": ")

# print(username)
# print(video_title)
# print(video_description)
# print(hashtags)

# Chuẩn hoá tên tài khoản (bỏ khoảng trắng đầu cuối)
print(f"Tên tài khoản: {username.strip()}")

# Chuẩn hoá tiêu đề (bỏ khoảng trắng đầu cuối, viết hoa chữ cái đầu mỗi từ)
print(f"Tiêu đề video: {video_title.strip().title()}")

# Chuẩn hoá mô tả (bỏ khoảng trắng đầu cuối)
print(f"Mô tả video: {video_description.strip()}")

# Hiển thị độ dài mô tả video
print(f"Hiển thị độ dài mô tả video: {len(video_description)}")

# Hiển thị số lượng từ trong mô tả (không dùng mảng)
# 1. Dùng split
print(f"Độ dài mô tả video: {len(video_description.split(" "))}")

# Chuẩn hoá, loại bỏ dấu câu
# string = "Tôi tên là A, Tôi rất vui khi gặp mọi người. (muốn làm quen mọi người)"
specific_character = "!?{}()-_=+.,;:"

for character in specific_character:
    new_video_description = video_description.replace(character, " ")

# "  " replace " "
while "  " in new_video_description:
    new_video_description = new_video_description.replace("  ", " ")

print(f"Hiển thị số lượng từ trong mô tả: {len(new_video_description.split())}")

# Chuẩn hoá danh sách hashtash (Loại bỏ khoảng trắng)
new_hashtags = hashtags.replace(",", " ")

while "  " in new_hashtags:
    new_hashtags = new_hashtags.replace("  ", " ")

print(f"Số lượng hashtag là: {len(new_hashtags.split())}")

# Mô tả video chuyển thành chữ thường
print(f"Mô tả video chuyển thành chữ thường: {video_description.lower()}")

# Mô tả video chuyển thành chữ hoa
print(f"Mô tả video chuyển thành chữ hoa: {video_description.upper()}")