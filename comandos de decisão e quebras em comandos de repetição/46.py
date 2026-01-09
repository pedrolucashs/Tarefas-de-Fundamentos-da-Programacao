texto = input()
texto_inv = texto[::-1]

fi_inv = ''
fi_ori = ''
for char in texto_inv:
    if char.isalpha():
        fi_inv += char
for char in texto:
    if char.isalpha():
        fi_ori += char

if fi_inv.lower() == fi_ori.lower():
    print('True')
else:
    print('False')
