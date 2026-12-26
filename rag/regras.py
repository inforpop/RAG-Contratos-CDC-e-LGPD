"""Regras de verificação. Os padrões rodam sobre texto sem acento e em minúsculas.

nivel: "alta" = indício de desacordo com a lei; "media" = ponto de atenção; "info" = observação.
"""
import re

R = []


def regra(id, contexto, nivel, titulo, artigos, padrao, motivo, ajuste, exceto=None):
    R.append(dict(id=id, contexto=contexto, nivel=nivel, titulo=titulo, artigos=artigos,
                  padrao=re.compile(padrao), motivo=motivo, ajuste=ajuste,
                  exceto=re.compile(exceto) if exceto else None))


NUM = {"um": 1, "uma": 1, "dois": 2, "duas": 2, "tres": 3, "quatro": 4, "cinco": 5, "seis": 6, "sete": 7,
       "oito": 8, "nove": 9, "dez": 10, "doze": 12, "quinze": 15, "vinte": 20}
N = r"(\d{1,3}|" + "|".join(NUM) + r")"


def numero(s):
    return NUM[s] if s in NUM else int(s)


# ---------------------------------------------------------------- CONSUMO (CDC)
C = "consumo"
regra("cdc-responsabilidade", C, "alta", "Exclusão da responsabilidade do fornecedor", ["CDC-51", "CDC-25"],
      r"(nao (se )?(responsabiliza|respondera|responde|sera responsavel|tera (qualquer )?responsabilidade|assume (qualquer )?responsabilidade)|(isent[ao]|exime|exonera)\w*( se)? de (toda |qualquer |todas? e qualquer )?responsabilidade)",
      "Cláusula que exclui ou reduz a responsabilidade do fornecedor por vícios ou danos é nula nas relações de consumo.",
      "Retire a exclusão. Havendo limitação legítima, descreva a situação específica (por exemplo, culpa exclusiva do consumidor).",
      r"(culpa exclusiva|nao se exime|nao exime|dados pessoais|vazamento)")
regra("cdc-reembolso", C, "alta", "Negativa de reembolso", ["CDC-51", "CDC-49"],
      r"(nao (havera|sera|serao|tera direito a|fara jus a|caber\w*)[^.;]{0,50}(reembols|devolu|restitui|estorn|ressarci)|sem (direito a )?(reembolso|devolucao|restituicao)|(valores?|taxas?|quantias?)[^.;]{0,40}nao (sao )?reembolsave)",
      "É nula a cláusula que retira do consumidor a opção de reembolso prevista no Código. Em compra pela internet ou telefone, há ainda sete dias para desistir com devolução integral.",
      "Preveja a devolução nos casos legais e, se houver retenção, em valor proporcional e justificado.",
      r"(apos (o prazo de )?(7|sete)|direito de arrependimento sera|perda (total|integral))")
regra("cdc-preco", C, "alta", "Mudança de preço por decisão só do fornecedor", ["CDC-51", "CDC-39"],
      r"((reajust|alter|aument|major|modific)\w*[^.;]{0,60}(preco|valor|mensalidade|tarifa|taxa)\w*[^.;]{0,80}(a qualquer (tempo|momento)|unilateral|a seu (exclusivo )?criterio|sem (previo )?aviso)|(preco|valor|mensalidade|tarifa)\w*[^.;]{0,70}(reajust|alter|aument|major|modific)\w*[^.;]{0,70}(a qualquer (tempo|momento)|unilateral|a seu (exclusivo )?criterio|sem (previo )?aviso))",
      "A lei anula a cláusula que permite ao fornecedor variar o preço de maneira unilateral.",
      "Defina índice, periodicidade e aviso prévio para o reajuste.",
      r"(nao podera|vedad[ao]|proibid[ao])")
regra("cdc-conteudo", C, "alta", "Alteração unilateral do contrato", ["CDC-51"],
      r"((alterar|modificar|mudar)[^.;]{0,50}(contrato|termos|condicoes|servico|clausulas|qualidade)[^.;]{0,80}(a qualquer (tempo|momento)|unilateral|a seu (exclusivo )?criterio|sem (previo )?aviso)|(unilateralmente|a qualquer (tempo|momento))[^.;]{0,30}(alterar|modificar|mudar)[^.;]{0,40}(contrato|termos|condicoes|servico|clausulas))",
      "É nula a cláusula que autoriza o fornecedor a mudar sozinho o conteúdo ou a qualidade do contrato depois de assinado.",
      "Exija aceite do consumidor para mudanças e permita a saída sem multa.",
      r"(nao podera|vedad[ao]|proibid[ao]|mutuo acordo)")
regra("cdc-cancelar", C, "alta", "Cancelamento unilateral pelo fornecedor", ["CDC-51"],
      r"(contratada|empresa|fornecedora?|prestadora|academia|escola|operadora|banco)[^.;]{0,40}(podera|pode|reserva-se o direito de)[^.;]{0,40}(cancelar|rescindir|encerrar|suspender)[^.;]{0,80}(a qualquer (tempo|momento)|unilateral|sem (previo )?aviso|a seu (exclusivo )?criterio|imotivada)",
      "O cancelamento unilateral só é aceito se o mesmo direito for dado ao consumidor.",
      "Dê às duas partes o mesmo direito, com aviso prévio.",
      r"(qualquer das partes|ambas as partes|igual direito|nao podera)")
regra("cdc-arbitragem", C, "alta", "Arbitragem obrigatória", ["CDC-51"],
      r"((obrigatori|compulsori|exclusiv|necessariamente)\w*[^.;]{0,60}arbitra(gem|l)|arbitra(gem|l)[^.;]{0,60}(obrigatori|compulsori|exclusiv|necessariamente)\w*|(conflito|litigio|controversia|divergencia)s?[^.;]{0,60}(serao|sera)[^.;]{0,40}(arbitragem|arbitral))",
      "É nula a cláusula que impõe arbitragem ao consumidor. Ela só produz efeito se ele tomar a iniciativa ou concordar depois do conflito.",
      "Torne a arbitragem facultativa e preserve o acesso ao Judiciário.",
      r"(facultativ|opcional|se o consumidor (concordar|optar)|nao (e|sera) obrigatori)")
regra("cdc-prova", C, "alta", "Ônus da prova contra o consumidor", ["CDC-51", "CDC-6"],
      r"(onus da prova[^.;]{0,60}(consumidor|contratante|cliente|aluno|comprador)|(cabera|cabe|compete)[^.;]{0,20}(consumidor|contratante|cliente|comprador)[^.;]{0,25}(provar|comprovar|demonstrar)[^.;]{0,50}(defeito|falha|vicio|culpa))",
      "O contrato não pode inverter o ônus da prova em prejuízo do consumidor. A lei permite ao juiz inverter a favor dele.",
      "Retire a cláusula.", r"inversao do onus da prova (em|a) favor do consumidor")
regra("cdc-terceiros", C, "alta", "Transferência de responsabilidade a terceiros", ["CDC-51", "CDC-7"],
      r"(responsabilidade (e|sera) (exclusiva|unica)(mente)? (do|da|de) (fabricante|terceiro|transportadora|parceir|assistencia|fornecedor de)|transfer\w+[^.;]{0,30}responsabilidade[^.;]{0,30}terceiro)",
      "É nula a cláusula que transfere a terceiros a responsabilidade do fornecedor. Na cadeia de consumo, a regra é a solidariedade.",
      "Assuma a responsabilidade perante o consumidor e trate do ressarcimento entre as empresas em outro contrato.")
regra("cdc-parcelas", C, "alta", "Perda total do que foi pago", ["CDC-53", "CDC-51"],
      r"((perda|perdera|perder|retencao|retera|reter)[^.;]{0,30}(total|integral|integralidade|todas?|todos)[^.;]{0,50}(parcelas|prestacoes|valores|quantias|pag[ao]s?))",
      "Perder tudo o que foi pago coloca o consumidor em desvantagem exagerada. Em compra parcelada de móvel ou imóvel, a lei anula a cláusula expressamente.",
      "Limite a retenção a um percentual razoável e justificado.", r"(vedad|nao havera perda|nao perdera)")
regra("cdc-arrependimento", C, "alta", "Renúncia ao direito de arrependimento", ["CDC-49", "CDC-51"],
      r"((renuncia|abre mao|nao (se aplica|tera|ha|havera))[^.;]{0,50}(arrependimento|desistencia|desistir)|arrependimento[^.;]{0,30}nao (se aplica|e aplicavel|sera aceito))",
      "Em contratação fora do estabelecimento comercial, o prazo de sete dias para desistir não pode ser retirado por contrato.",
      "Inclua o prazo de sete dias com devolução integral quando a venda for a distância.")
regra("cdc-casada", C, "alta", "Venda casada", ["CDC-39"],
      r"((contratacao|aquisicao|compra|adesao)[^.;]{0,60}(condicionad[ao]|vinculad[ao])[^.;]{0,30}(a|ao)[^.;]{0,20}(contratacao|aquisicao|compra|adesao)|obrigad[ao] a (contratar|adquirir|comprar)[^.;]{0,50}(seguro|titulo|produto|servico|plano)|venda casada)",
      "Condicionar um produto ou serviço à compra de outro é prática abusiva.",
      "Ofereça o item adicional como opção, com aceite separado.", r"(vedad|proibid|nao (e|ha|constitui)|sem venda casada)")
regra("cdc-garantia", C, "alta", "Exclusão da garantia legal", ["CDC-24", "CDC-51"],
      r"((sem|nao (possui|tem|ha|oferece|havera|tera))( qualquer)? garantia( legal)?\b|renuncia[^.;]{0,30}garantia)",
      "A garantia legal vale mesmo sem estar escrita e não pode ser afastada.",
      "Informe a garantia legal (30 ou 90 dias) e, se quiser, uma garantia adicional.",
      r"(garantia locaticia|sem garantia de resultado)")
regra("cdc-renuncia", C, "alta", "Renúncia a direitos do consumidor", ["CDC-51", "CDC-1"],
      r"(consumidor|contratante|cliente|aluno|comprador)[^.;]{0,30}(renuncia|abre mao)[^.;]{0,50}(direito|indenizacao|acao judicial|reclam)",
      "Os direitos do Código são de ordem pública. Em regra, a renúncia por contrato é nula.",
      "Retire a renúncia.", r"(arrependimento|nao renuncia|dados)")
regra("cdc-cobranca", C, "media", "Custos de cobrança só para o consumidor", ["CDC-51"],
      r"((honorarios|custos|despesas) (de |com |da )?(cobranca|advocatici\w+))",
      "Obrigar o consumidor a pagar custos de cobrança é nulo se ele não tiver o mesmo direito contra o fornecedor.",
      "Dê o mesmo direito às duas partes ou retire a cobrança.", r"(ambas as partes|igual direito|mesmo direito|qualquer das partes)")
regra("cdc-foro", C, "media", "Escolha de foro que pode dificultar a defesa", ["CDC-101", "CDC-51"],
      r"(foro da comarca|eleg\w+[^.;]{0,20}foro|foro de eleicao|renuncia[^.;]{0,20}qualquer outro)",
      "O consumidor pode acionar o fornecedor no próprio domicílio. Foro distante escolhido em contrato de adesão pode ser afastado.",
      "Use o foro do domicílio do consumidor.", r"foro (da comarca )?do domicilio do (consumidor|contratante|cliente)")
regra("cdc-renovacao", C, "media", "Renovação automática", ["CDC-39", "CDC-6"],
      r"renova\w*[^.;]{0,20}automatic",
      "A renovação automática sem aviso e sem saída simples pode ser considerada abusiva.",
      "Avise antes do vencimento e permita recusar sem custo.", r"(nao (sera|havera)|mediante aviso previo de)")

# ---------------------------------------------------------------- LOCAÇÃO
L = "locacao"
regra("inq-salario", L, "alta", "Aluguel ligado ao salário mínimo ou a moeda estrangeira", ["INQ-17"],
      r"((aluguel|reajust\w*|valor)[^.;]{0,90}(salarios? minimos?|dolar|euro\b|moeda estrangeira|variacao cambial))",
      "A lei proíbe fixar o aluguel em moeda estrangeira ou vinculá-lo ao câmbio ou ao salário mínimo.",
      "Use valor em reais e um índice como IPCA ou IGP-M.", r"(vedad|proibid|nao (sera|podera))")
regra("inq-despejo", L, "alta", "Retomada do imóvel sem ação judicial", ["INQ-5"],
      r"(troca\w*[^.;]{0,20}fechadura|(retomar|retomada|desocup\w+|retirar)[^.;]{0,70}(sem|independente(mente)? de)[^.;]{0,25}(acao|ordem|medida|autorizacao|processo|decisao)( judicial)?|(cortar|corte|interromper|suspender)[^.;]{0,30}(agua|luz|energia|gas)\b)",
      "Mesmo com atraso, o locador só retoma o imóvel por ação de despejo. Trocar fechadura ou cortar água e luz é irregular.",
      "Remeta a retomada ao procedimento judicial.", r"(vedad|proibid|nao podera)")
regra("inq-extra", L, "alta", "Despesas extraordinárias de condomínio cobradas do locatário", ["INQ-22"],
      r"(locatari[oa]|inquilin[oa])[^.;]{0,130}(despesas? extraordinaria|fundo de (reserva|obras)|taxas? extra)",
      "Despesas extraordinárias, como obras estruturais e formação do fundo de reserva, cabem ao locador.",
      "Atribua ao locatário só as despesas ordinárias.",
      r"(locador[a]?[^.;]{0,30}(pagara|arcara|responsavel)[^.;]{0,40}extraordinaria|extraordinarias?[^.;]{0,30}(locador|proprietari)|exceto|salvo|nao (pagara|respondera))")
regra("inq-taxa", L, "alta", "Taxa de intermediação ou de contrato cobrada do locatário", ["INQ-22", "INQ-43"],
      r"((locatari[oa]|inquilin[oa])[^.;]{0,100}(taxa|despesas?|custos?)[^.;]{0,25}(intermediacao|elaboracao (do|de) contrato|de contrato|cadastr|administracao imobiliaria|imobiliaria))",
      "Taxas de administração imobiliária e de intermediação, incluindo a verificação de idoneidade do pretendente, são do locador.",
      "Passe esses custos ao locador.", r"(por conta do locador|pelo locador|vedad|nao pagara)")
regra("inq-prorrogacao", L, "alta", "Renúncia à prorrogação ou à renovação", ["INQ-45", "INQ-47", "INQ-51"],
      r"(renuncia|abre mao)[^.;]{0,70}(prorrogacao|renovacao|renovatoria)",
      "São nulas as cláusulas que afastam a prorrogação prevista em lei ou o direito à renovação.",
      "Retire a renúncia.")
regra("inq-multa", L, "alta", "Multa por devolução antecipada sem proporcionalidade", ["INQ-4"],
      r"(multa[^.;]{0,160}(integral|independente(mente)? do (prazo|tempo|periodo)|sem (qualquer )?(reducao|proporcionalidade)|nao sera (reduzida|proporcional))|(devolu|desocup|rescis)\w*[^.;]{0,140}(todos os alugueis|totalidade dos alugueis))",
      "A multa por devolução antecipada deve ser proporcional ao período que falta cumprir.",
      "Escreva que a multa será calculada proporcionalmente ao tempo restante.", r"(proporcional(mente)? ao)")
regra("inq-visita", L, "alta", "Entrada do locador sem combinar", ["INQ-23", "INQ-22"],
      r"(locador[a]?|proprietari[oa]|imobiliaria)[^.;]{0,60}(entrar|ingressar|vistoriar|visitar|acessar|acesso)[^.;]{0,80}(a qualquer (tempo|momento|hora)|sem (previo )?aviso|independente(mente)? de aviso)",
      "O locador deve garantir o uso pacífico do imóvel. A vistoria precisa de dia e hora combinados.",
      "Preveja aviso prévio e horário combinado.", r"(nao podera|vedad)")
regra("inq-preferencia", L, "media", "Renúncia à preferência de compra", ["INQ-27"],
      r"(renuncia|abre mao)[^.;]{0,60}preferencia",
      "O locatário tem preferência em igualdade de condições se o imóvel for vendido. A validade da renúncia antecipada é discutível.",
      "Retire a renúncia e preveja a comunicação da venda.")
regra("inq-benfeitorias", L, "info", "Renúncia à indenização por benfeitorias", ["INQ-35"],
      r"((renuncia|abre mao|sem direito|nao (tera|cabera|havera))[^.;]{0,80}(benfeitoria|retencao)|benfeitoria\w*[^.;]{0,90}(sem direito|nao (serao|sera|darao|gera)|renuncia))",
      "Na locação de imóvel urbano, essa renúncia é admitida (Lei do Inquilinato, art. 35, e Súmula 335 do STJ).",
      "Nada a corrigir. Combine por escrito, antes da obra, quem paga.")
regra("inq-reajuste", L, "alta", "Reajuste em prazo menor que um ano", ["INQ-17"],
      r"(reajust\w*[^.;]{0,60}(mensal|trimestral|semestral|a cada (3|tres|4|quatro|6|seis) meses))",
      "O reajuste por índice não pode ocorrer em intervalo menor que um ano (Lei nº 10.192/2001, art. 2º).",
      "Preveja reajuste anual.", r"(vedad|nao sera)")

# ---------------------------------------------------------------- DADOS PESSOAIS (LGPD)
D = "lgpd"
DADOS = r"(dados( pessoais)?|informacoes pessoais|informacoes cadastrais)"
regra("lgpd-generico", D, "alta", "Autorização genérica para usar dados", ["LGPD-8", "LGPD-6"],
      DADOS + r"[^.;]{0,120}((para )?(quaisquer|qualquer|todo e qualquer|todos os) (fins?|finalidades?)|qualquer que seja a finalidade|sem restric|(da forma|como) (que )?(melhor )?(entender|julgar))",
      "O consentimento precisa ter finalidade determinada. Autorização genérica é nula.",
      "Liste cada finalidade e os dados usados em cada uma.", r"(nao (serao|sera|podera\w*)|vedad)")
regra("lgpd-irrevogavel", D, "alta", "Consentimento irrevogável", ["LGPD-8", "LGPD-18"],
      r"((irrevogave|irretratave)[^.;]{0,120}" + DADOS + "|" + DADOS + r"[^.;]{0,140}(irrevogave|irretratave|nao podera (ser )?revog))",
      "O titular pode revogar o consentimento a qualquer momento, de forma gratuita e facilitada.",
      "Informe como revogar e por qual canal.")
regra("lgpd-terceiros", D, "alta", "Compartilhamento amplo ou venda de dados", ["LGPD-9", "LGPD-7", "LGPD-18"],
      r"((compartilh|ceder|cessao|cedid|vend[ae]|vendid|comercializ|repass|transferi)\w*[^.;]{0,60}" + DADOS + r"[^.;]{0,90}(terceiros|parceir|qualquer empresa|empresas)|" + DADOS + r"[^.;]{0,60}(compartilh|cedid|vendid|comercializ|repass|transferi)\w*[^.;]{0,90}(terceiros|parceir|qualquer empresa|empresas))",
      "O titular deve saber com quem os dados são compartilhados e para quê. Compartilhamento aberto a terceiros contraria a transparência e a finalidade.",
      "Identifique os destinatários ou categorias, a finalidade e a base legal.",
      r"(nao (serao|sera|havera|podera\w*|compartilh\w*)|vedad|somente (com|quando)|apenas (com|quando)|exceto por obrigacao legal|obrigacao legal|exclusivamente para)")
regra("lgpd-vazamento", D, "alta", "Exclusão de responsabilidade por vazamento", ["LGPD-42", "LGPD-46"],
      r"(nao (se )?(responsabiliza|responde|respondera|sera responsavel)|isent[ao])[^.;]{0,90}(vazamento|acesso nao autorizado|incidente|invasao|dados pessoais)",
      "Quem trata dados deve protegê-los e reparar os danos causados por violação à lei.",
      "Descreva as medidas de segurança e o procedimento em caso de incidente.")
regra("lgpd-renuncia", D, "alta", "Renúncia aos direitos do titular", ["LGPD-18", "LGPD-17"],
      r"(renuncia|abre mao)[^.;]{0,90}(dados|lgpd|13\.?709|privacidade)|nao podera[^.;]{0,40}(solicitar|pedir|exigir)[^.;]{0,40}(exclusao|eliminacao|correcao|acesso)[^.;]{0,20}dados",
      "O contrato não pode retirar os direitos de acesso, correção, eliminação e revogação.",
      "Retire a renúncia e informe o canal de atendimento ao titular.")
regra("lgpd-prazo", D, "media", "Guarda de dados sem prazo", ["LGPD-15", "LGPD-16"],
      DADOS + r"[^.;]{0,140}(prazo indeterminado|tempo indeterminado|indefinidamente|permanentemente|para sempre)",
      "Atingida a finalidade, os dados devem ser eliminados, salvo exceções como obrigação legal.",
      "Informe o prazo ou o critério de guarda.", r"(nao serao|vedad)")
regra("lgpd-sensivel", D, "media", "Uso de dados sensíveis", ["LGPD-11", "LGPD-5"],
      r"(biometri\w+|reconhecimento facial|impress(ao|oes) digita(l|is)|dados (de|sobre) saude|laudo medico|exames? medicos?|atestado medico|historico medico|religi(ao|osa)|orientacao sexual|dados sensiveis)",
      "Dado sensível exige consentimento específico e destacado, ou outra hipótese legal.",
      "Destaque o consentimento, diga a finalidade e ofereça alternativa quando possível.",
      r"(consentimento (especifico|expresso)[^.;]{0,30}destacad|nao (coleta|trata|serao coletad))")
regra("lgpd-internacional", D, "media", "Envio de dados ao exterior", ["LGPD-33"],
      r"(transferencia internacional|" + DADOS + r"[^.;]{0,90}(exterior|outros? pais|fora do brasil)|servidores?[^.;]{0,30}(exterior|estados unidos|fora do brasil))",
      "A transferência internacional só é permitida nas hipóteses da lei.",
      "Informe o país, a finalidade e a garantia usada, como cláusulas-padrão contratuais.", r"(nao (serao|sera|havera)|vedad|clausulas-padrao)")
regra("lgpd-crianca", D, "media", "Dados de crianças ou adolescentes", ["LGPD-14"],
      r"(dados|imagem|cadastro)[^.;]{0,60}(crianca|menor(es)? de idade|adolescente|alun[oa]s? menor)",
      "Vale o melhor interesse da criança ou do adolescente. Para crianças, é previsto consentimento específico e destacado de um dos pais ou responsável.",
      "Crie um termo separado para o responsável.", r"consentimento (especifico|expresso)")
regra("lgpd-marketing", D, "media", "Uso de dados para publicidade", ["LGPD-9", "LGPD-10"],
      DADOS + r"[^.;]{0,140}(marketing|publicidade|promoc|mala direta|ofertas)",
      "A publicidade é uma finalidade separada da execução do contrato e precisa de base legal própria.",
      "Use uma opção separada, desmarcada por padrão, com saída fácil.", r"(nao (serao|sera)|mediante (consentimento|autorizacao) (especific|separad))")
