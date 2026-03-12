vendas = float(input("Digite o valor total das vendas: "))
comissao = 4/100
amais = vendas * comissao
fixo = float(input("Digite seu salario fixo: "))
salariofinal = amais + fixo

    
print ("Comissão: R$%5.2f" % amais)
print ("Salário do mês: R$%5.2f" % salariofinal)


if salariofinal > 2000:
    print("Esse mês você arrasou nas vendas!!")
else:
    print ("Poxa, você pode fazer melhor da proxima!! #confia #mindset")
