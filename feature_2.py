account_username =  input("Mời bạn nhập vào tài khoản ban đầu: ")
specific_character = "!?{}()-_=+.,;:@"


for char in specific_character:
    account_username = account_username.replace(char, "")
# 2 dấu
while "  " in account_username:
    account_username = account_username.replace("  ", " ")

while " " in account_username:
    account_username = account_username.replace(" ", "")
    
    
formatted_username = "@" + account_username
print(formatted_username)