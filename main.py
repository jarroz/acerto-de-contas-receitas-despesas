print("=" * 50)
print("RECEITAS E DESPESAS".center(50))
print("=" * 50)
valor_atual = float(input("Informe o valor que você tem atualmente (em R$):\nR$").replace(",", "."))
ganho_servico = 0
total_vales = 0
lista_vales = []
lista_servicos = []
lista_contas = []
hoje = int(input("Informe o dia de hoje (1 a 31): "))
while True:
    print("\n" + "=" * 50)
    print("MENU".center(50))
    print("=" * 50)
    registro = int(input("O que deseja fazer?\n[1] Registrar serviço\n[2] Registrar vale\n[3] Cadastrar conta a pagar\n[4] Ver contas a pagar\n[5] Marcar conta como paga\n[6] Resumo e saldo previsto\n[7] Finalizar Programa\nResposta: "))
    if registro == 1:
        servicos = {
            "Descrição": input("Descrição do serviço: "),
            "Valor": float(input("Valor do serviço: ").replace(",", ".")),
            "Ocorrência": int(input("Quantidade de vezes que o serviço foi realizado: ")),
            "Data de entrega": input("Data de entrega (dd/mm/aaaa): ")
        }
        total_servico = servicos["Valor"]*servicos["Ocorrência"]
        servicos["Total"] = total_servico
        lista_servicos.append(servicos)

        ganho_servico += total_servico
        valor_atual += total_servico

    elif registro == 2:
        vale = float(input("Valor do vale: R$").replace(",", "."))
        data_vale = input("Data que recebeu o vale (dd/mm/aaaa): ")
        lista_vales.append({"Valor": vale, "Data": data_vale})
        total_vales += vale
        valor_atual -= vale

    elif registro == 3:
        conta = {
            "Descrição": input("Descrição da conta: "),
            "Valor": float(input("Valor da conta: R$").replace(",", ".")),
            "Vencimento": int(input("Dia do vencimento (1 a 31): ")),
            "Pago": False
        }
        lista_contas.append(conta)
        print("Conta cadastrada!")

    elif registro == 4:
        print("CONTAS A PAGAR")
        if len(lista_contas) == 0:
            print("Nenhuma conta cadastrada.")
        numero = 0
        for conta in lista_contas:
            numero += 1
            if conta["Pago"]:
                situacao = "PAGA"
            elif conta["Vencimento"] < hoje:
                situacao = "VENCIDA"
            elif conta["Vencimento"] - hoje <= 3:
                situacao = "ATENÇÃO"
            else:
                situacao = "EM DIA"
            print(f"{numero}. {conta['Descrição']} - R${conta['Valor']:.2f} - dia {conta['Vencimento']} - {situacao}")

    elif registro == 5:
        numero = int(input("Número da conta que foi paga: "))
        if numero >= 1 and numero <= len(lista_contas):
            conta = lista_contas[numero - 1]
            if conta["Pago"]:
                print("Essa conta já está paga.")
            else:
                conta["Pago"] = True
                valor_atual -= conta["Valor"]
                print("Conta marcada como paga!")
        else:
            print("Número inválido.")

    elif registro == 6:
        total_pagar = 0
        for conta in lista_contas:
            if not conta["Pago"]:
                total_pagar += conta["Valor"]
        saldo_previsto = valor_atual - total_pagar
        print("\n" + "=" * 50)
        print("RESUMO".center(50))
        print("=" * 50)
        print(f"Valor atual: R${valor_atual:.2f}")
        print(f"Contas a pagar (pendentes): R${total_pagar:.2f}")
        print(f"Saldo previsto: R${saldo_previsto:.2f}")
        if saldo_previsto < 0:
            print("ALERTA: as contas pendentes passam do valor que você tem.")

    elif registro == 7:
        print(">>> SISTEMA FINALIZADO <<<")
        break
        
    else:
        print("Opção inválida.")

print("\n" + "=" * 50)
print("SERVIÇOS REALIZADOS".center(50))
print("=" * 50)
for item in lista_servicos:
    print(f"{item['Data de entrega']} - {item['Descrição']} -> {item['Valor']:.2f} x {item['Ocorrência']} = R${item['Total']:.2f}")

if len(lista_vales) > 0:
    print("\n" + "=" * 50)
    print("VALES RECEBIDOS".center(50))
    print("=" * 50)
    for item in lista_vales:
        print(f"{item['Data']} -> R${item['Valor']:.2f}")

valor_bruto = ganho_servico
valor_liquido = valor_bruto - total_vales
print("\n" + "=" * 50)
print("RELATÓRIO FINAL".center(50))
print("=" * 50)
print(f"Valor total adquirido: R${valor_atual:.2f}")
print(f"Valor adquirido com os serviços: R${ganho_servico:.2f}")
print(f"Valor descontado em vales: R${total_vales:.2f}")
print(f"Valor bruto (serviços): R${valor_bruto:.2f}")
print(f"Valor líquido (bruto - vales): R${valor_liquido:.2f}")
