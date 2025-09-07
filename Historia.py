# Solicita as palavras ao usuário
lugar = input("Digite um lugar: ")
pessoa_famosa = input("Digite o nome de uma pessoa: ")
objeto = input("Digite um objeto: ")
cor = input("Digite uma cor: ")
verbo = input("Digite um verbo: ")
numero = input("Digite um número: ")

# Monta a historinha engraçada
historia = (
    f"Um belo dia fui no {lugar}, e encontrei o(a) {pessoa_famosa} girando um(a) {objeto} {cor}. "
    f"Do nada! Ele começou {verbo} sem parar, e isso durou por {numero} horas! 😂"
)

# Mostra a história final
print("\nEssa foi sua história:\n")
print(historia)