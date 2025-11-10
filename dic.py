def zip(x):
    dicionario = {}
    x = x.split()
    cont = 0
    for i in x:
        if i not in dicionario:
            dicionario[i] = cont
            cont += 1
    novo_texto = ''
    for i in x:
        novo_texto += str(dicionario[i])
    return(novo_texto,dicionario)
zipado,dicionario = zip('Eu fui na padaria hoje e hoje e hoje e hoje hoje hoje hoje ')

def listando(dicionario):
    lista = []
    palavra = ''
    for i in dicionario:
        palavra = i
        lista.append(palavra)
    return lista
def dezip(compactado,lista):
    frase = ''
    for i in compactado:
        for j in range(len(lista)):
            if int(j) == int(i):
                frase += lista[j] + ' '
    return frase