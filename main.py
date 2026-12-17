import os
from lxml import etree

pasta = "xmls"
ns = {"nfe": "http://www.portalfiscal.inf.br/nfe"}

# Dicionário mapeando os códigos para as descrições

def main():
  descricoes_pag = {
      "01": "Dinheiro",
      "02": "Cheque",
      "03": "Cartão de Crédito",
      "04": "Cartão de Débito",
      "05": "Crédito Loja",
      "10": "Vale Alimentação",
      "11": "Vale Refeição",
      "12": "Vale Presente",
      "13": "Vale Combustível",
      "14": "Duplicata Mercantil",
      "15": "Boleto Bancário",
      "16": "Depósito Bancário",
      "17": "Pix",
      "18": "Pix Agendado",
      "19": "Transferência / TED / DOC",
      "20": "Pix Estático",
      "21": "Pix Dinâmico",
      "22": "Split de Pagamento",
      "90": "Sem pagamento",
      "99": "Outros",
  }

  totais = {}

  files = os.listdir(pasta)

  for arquivo in files:
      if arquivo.endswith(".xml"):
          caminho = os.path.join(pasta, arquivo)

          tree = etree.parse(caminho)
          root = tree.getroot()

          for pag in root.findall(".//nfe:pag", ns):
              for detpag in pag.findall("nfe:detPag", ns):
                  tPag = detpag.find("nfe:tPag", ns)
                  vPag = detpag.find("nfe:vPag", ns)

                  if tPag is not None and vPag is not None:
                      tipo = tPag.text
                      valor = float(vPag.text)

                      if tipo not in totais:
                          totais[tipo] = 0

                      totais[tipo] += valor

  print("Resumo de pagamentos\n")

  for tipo, total in totais.items():
      # Busca o nome correspondente. Se não achar, usa "Código Desconhecido"
      nome_forma = descricoes_pag.get(tipo, "Código Desconhecido")
      print(f"Forma {tipo} ({nome_forma}): R$ {total:.2f}")


main()