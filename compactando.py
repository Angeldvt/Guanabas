import dic as dic

escolha = input('So você quer compactar um arquivo, digite 0, se quer descompactar, digite 1: ')

if escolha != '0' and escolha != '1':
    while True:
        escolha = input('Digite uma escolha válida.')
        if escolha == '0' or escolha == '1':
            break
if escolha == 0:

    '''arquivo = input('Digite o nome do arquivo com o .txt no final: ')'''
    arquivo = 'texto.txt'
    with open(arquivo,'r') as arq:
        frase = arq.read()
        frase_compactada,dicionario = dic.zip(frase)

    '''novo_arquivo = input('Digite o nome do novo arquivo: ')'''
    novo_arquivo = 'descompactado'

    with open(novo_arquivo + '.NGL','w') as ngl:
        ngl.write(frase_compactada)
else:
    


    



