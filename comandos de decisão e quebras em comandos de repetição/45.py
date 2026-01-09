def funcao(texto, desloc):
    resultado = ''
   
    for char in texto:
        if 'A' <= char <= 'Z':
            nova_pos = (ord(char) - ord('A') + desloc) % 26
            nova_letra = chr(nova_pos + ord('A'))
            resultado += nova_letra
        else:
            resultado += char
    
    return resultado