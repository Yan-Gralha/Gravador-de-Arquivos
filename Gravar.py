# Usar o modo de escrita "w" faz com que crie um arquivo caso ele 
# não exista e se existir o reescreve
arquivo = open("exemplo.txt", "w")

arquivo.write("Bem vindo ao novo arquivo!\n")
arquivo.write("Esse arquivo é apenas um exemplo de como criar e reescrever arquivos em python.")

arquivo.close()

# O modo "r" é apenas para leitura
leitura=open("exemplo.txt", "r")
print(leitura.read())
leitura.close()