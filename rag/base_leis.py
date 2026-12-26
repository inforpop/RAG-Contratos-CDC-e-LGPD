"""Base de conhecimento: RESUMOS dos artigos (não é o texto literal da lei).

Cada item: (artigo, título, resumo, palavras-chave para a busca).
Para acrescentar o texto literal do Planalto, rode: python atualizar_leis.py
"""

LEIS = {
    "CDC": {"nome": "Código de Defesa do Consumidor", "numero": "Lei nº 8.078/1990", "icone": "🛒",
            "url": "https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm"},
    "LGPD": {"nome": "Lei Geral de Proteção de Dados", "numero": "Lei nº 13.709/2018", "icone": "🔐",
             "url": "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm"},
    "INQ": {"nome": "Lei do Inquilinato", "numero": "Lei nº 8.245/1991", "icone": "🏠",
            "url": "https://www.planalto.gov.br/ccivil_03/leis/l8245.htm"},
}

CDC = [
("1", "Finalidade do Código", "As normas de proteção ao consumidor são de ordem pública e interesse social, por isso o contrato não pode afastá-las.", "ordem pública afastar lei"),
("2", "Quem é consumidor", "Consumidor é a pessoa física ou jurídica que adquire ou usa produto ou serviço como destinatária final. A coletividade que participa da relação de consumo é equiparada.", "definição consumidor destinatário final empresa"),
("3", "Quem é fornecedor", "Fornecedor é quem produz, vende, importa ou presta serviços no mercado. Serviço é a atividade remunerada, inclusive bancária, financeira, de crédito e securitária, exceto a trabalhista.", "definição fornecedor banco serviço produto loja"),
("4", "Política Nacional das Relações de Consumo", "A política busca atender às necessidades do consumidor com respeito à dignidade, saúde e segurança, com transparência, boa-fé e equilíbrio entre as partes.", "boa-fé vulnerabilidade transparência"),
("6", "Direitos básicos do consumidor", "São direitos básicos: segurança, informação clara, proteção contra publicidade enganosa e cláusulas abusivas, revisão de prestações desproporcionais, reparação de danos, acesso à Justiça e possibilidade de inversão do ônus da prova a favor do consumidor.", "direitos informação revisão reparação danos ônus da prova"),
("7", "Responsabilidade solidária", "Quando a ofensa tem mais de um autor, todos respondem solidariamente pela reparação. Direitos previstos em outras normas se somam aos do Código.", "solidária vários fornecedores"),
("12", "Defeito do produto", "Fabricante, produtor, construtor e importador respondem, sem necessidade de culpa, pelos danos causados por defeitos do produto ou por informação insuficiente.", "acidente produto defeito fabricante"),
("14", "Defeito do serviço", "O prestador de serviço responde, sem necessidade de culpa, pelos danos causados por falha na prestação. A responsabilidade do profissional liberal depende de culpa.", "falha serviço dano hotel estacionamento internet"),
("18", "Produto com vício", "Os fornecedores respondem solidariamente por vícios do produto. Não resolvido em 30 dias, o consumidor escolhe entre troca, devolução do valor corrigido ou abatimento do preço.", "conserto troca produto quebrado trinta dias assistência técnica"),
("20", "Serviço malfeito", "Diante de vício do serviço, o consumidor escolhe entre refazer o serviço sem custo, receber o valor de volta corrigido ou obter abatimento proporcional.", "refazer serviço mal feito reembolso abatimento"),
("24", "Garantia legal obrigatória", "A garantia legal existe mesmo que o contrato não a mencione, e o fornecedor não pode se livrar dela por contrato.", "garantia legal sem garantia exclusão"),
("25", "Proibição de excluir a indenização", "É proibida a cláusula que impeça, exonere ou reduza a obrigação de indenizar. Havendo mais de um causador do dano, todos respondem.", "isenção de responsabilidade indenizar exonerar"),
("26", "Prazo para reclamar de vícios", "O prazo para reclamar de vício aparente é de 30 dias para itens não duráveis e 90 dias para duráveis. No vício oculto, conta a partir do momento em que o defeito aparece.", "prazo reclamar defeito noventa dias trinta dias"),
("27", "Prazo para pedir indenização", "O pedido de reparação por dano causado pelo produto ou serviço prescreve em cinco anos, contados do conhecimento do dano e de seu autor.", "prescrição cinco anos indenização"),
("30", "Oferta obriga o fornecedor", "Informação ou publicidade suficientemente precisa obriga quem a divulgou e passa a fazer parte do contrato.", "oferta anúncio propaganda preço cumprir"),
("31", "Informação da oferta", "A oferta deve informar em português, com clareza, características, quantidade, preço, garantia, validade, origem e riscos.", "informação preço claro anúncio"),
("35", "Descumprimento da oferta", "Se o fornecedor não cumpre a oferta, o consumidor pode exigir o cumprimento, aceitar equivalente ou desfazer o contrato com devolução corrigida e perdas e danos.", "não cumpriu oferta não entregou entrega"),
("37", "Publicidade enganosa ou abusiva", "É proibida a publicidade que induz a erro, inclusive por omitir dado essencial, e a que é discriminatória ou explora medo ou inexperiência.", "propaganda enganosa abusiva"),
("39", "Práticas abusivas", "São proibidas, entre outras: venda casada, envio de produto não pedido, vantagem manifestamente excessiva, serviço sem orçamento autorizado, aumento de preço sem justa causa e falta de prazo para cumprir a obrigação.", "venda casada prática abusiva cobrança não solicitado renovação automática"),
("40", "Orçamento prévio", "O prestador deve entregar orçamento prévio com mão de obra, materiais, condições de pagamento e datas. Em regra vale por dez dias e, depois de aprovado, obriga as partes.", "orçamento mão de obra conserto"),
("42", "Cobrança de dívidas", "O consumidor não pode ser exposto ao ridículo nem ameaçado na cobrança. Se pagar valor indevido, tem direito a receber em dobro o que pagou a mais, salvo engano justificável.", "cobrança indevida dobro ameaça constrangimento dívida"),
("43", "Cadastros de consumidores", "O consumidor tem acesso às informações sobre ele em cadastros e pode corrigi-las. Dados negativos não podem passar de cinco anos, e a abertura de cadastro deve ser comunicada por escrito.", "SPC Serasa negativação cadastro nome sujo"),
("46", "Contrato que não foi lido ou é confuso", "O contrato não obriga o consumidor que não teve chance de conhecer antes o seu conteúdo ou quando a redação dificulta entender o alcance.", "não li contrato letra miúda confuso"),
("47", "Interpretação a favor do consumidor", "As cláusulas são interpretadas da maneira mais favorável ao consumidor.", "dúvida cláusula ambígua interpretação"),
("49", "Direito de arrependimento", "Na contratação fora do estabelecimento, como internet, telefone ou domicílio, o consumidor pode desistir em sete dias e receber de volta tudo o que pagou, com correção.", "arrependimento desistir sete dias internet compra online devolução"),
("50", "Garantia contratual", "A garantia dada no contrato complementa a legal e deve ser escrita, com termo claro sobre alcance, prazo, lugar e custos.", "garantia estendida contratual termo"),
("51", "Cláusulas abusivas (nulas)", "São nulas, entre outras, as cláusulas que: excluem a responsabilidade do fornecedor; retiram o reembolso; transferem a responsabilidade a terceiros; criam desvantagem exagerada; invertem o ônus da prova contra o consumidor; impõem arbitragem; permitem mudar preço ou conteúdo ou cancelar de forma unilateral; e limitam o acesso ao Judiciário. A nulidade de uma cláusula não invalida, em regra, todo o contrato.", "cláusula abusiva nula unilateral arbitragem reembolso preço cancelamento foro"),
("52", "Crédito e financiamento", "No crédito, o fornecedor informa preço, juros, encargos, parcelas e total. A multa por atraso não pode passar de 2% da prestação, e a quitação antecipada reduz os juros proporcionalmente.", "multa atraso 2% juros financiamento quitação antecipada mora"),
("53", "Perda das parcelas pagas", "Em compra parcelada ou alienação fiduciária, é nula a cláusula que prevê a perda total das prestações já pagas quando o contrato é desfeito por falta de pagamento.", "perda total parcelas pagas imóvel veículo distrato"),
("54", "Contrato de adesão", "No contrato de adesão, o texto deve ser claro, com letra de tamanho 12 ou maior, e as cláusulas que limitam direitos do consumidor devem estar em destaque.", "adesão fonte doze destaque letra"),
("54-B", "Informação no crédito", "Na oferta de crédito, devem ser informados o custo efetivo total, a taxa de juros, os encargos por atraso, as parcelas e o direito à liquidação antecipada sem custo.", "custo efetivo total CET empréstimo superendividamento"),
("54-C", "Proibições na oferta de crédito", "É proibido, na oferta de crédito, esconder riscos, assediar o consumidor, principalmente idoso ou vulnerável, ou condicionar atendimento à desistência de ações judiciais.", "empréstimo idoso assédio crédito consignado"),
("101", "Foro do consumidor", "A ação de responsabilidade contra o fornecedor pode ser proposta no domicílio do consumidor.", "foro comarca domicílio processo ação"),
]

LGPD = [
("1", "Finalidade da LGPD", "A lei regula o tratamento de dados pessoais, inclusive digital, por pessoa física ou jurídica, para proteger a liberdade, a privacidade e o desenvolvimento da personalidade.", "privacidade proteção de dados"),
("3", "Quando a LGPD se aplica", "A lei alcança o tratamento feito no Brasil, a oferta de bens e serviços a pessoas no Brasil e os dados coletados no país, onde quer que a empresa tenha sede.", "aplicação território empresa estrangeira"),
("4", "Quando a LGPD não se aplica", "Ficam fora, entre outros, o uso por pessoa física para fins particulares e não econômicos, os fins jornalísticos e artísticos e a segurança pública.", "exceção uso particular jornalístico"),
("5", "Definições", "Define dado pessoal, dado sensível (como saúde, biometria, religião, origem racial, opinião política e filiação sindical), controlador, operador, encarregado, consentimento e tratamento.", "dado pessoal dado sensível controlador operador biometria CPF"),
("6", "Princípios", "O tratamento segue a boa-fé e os princípios de finalidade, adequação, necessidade, livre acesso, qualidade, transparência, segurança, prevenção, não discriminação e prestação de contas.", "finalidade necessidade coleta excessiva transparência"),
("7", "Bases legais", "Só se tratam dados com base legal, como consentimento, obrigação legal, execução de contrato, exercício de direitos em processo, proteção da vida, legítimo interesse ou proteção do crédito.", "base legal consentimento execução de contrato legítimo interesse coletar CPF"),
("8", "Regras do consentimento", "O consentimento deve ser demonstrável e, quando escrito em contrato, aparecer em cláusula destacada. Precisa ter finalidade determinada, porque autorização genérica é nula, e pode ser revogado a qualquer momento, de forma gratuita e facilitada.", "consentimento autorização genérica nula revogar destacada irrevogável"),
("9", "Informação ao titular", "O titular tem direito a informação clara sobre finalidade, forma e duração do tratamento, identidade e contato do controlador, uso compartilhado, responsabilidades e seus direitos.", "informar finalidade compartilhamento duração controlador aviso de privacidade"),
("10", "Legítimo interesse", "O legítimo interesse exige finalidade legítima em situação concreta, uso só dos dados estritamente necessários e transparência com o titular.", "legítimo interesse marketing"),
("11", "Dados sensíveis", "Dados sensíveis exigem consentimento específico e destacado, para finalidades específicas, ou uma das hipóteses legais que dispensam o consentimento.", "biometria saúde religião facial digital sensível laudo exame"),
("14", "Crianças e adolescentes", "O tratamento deve atender ao melhor interesse da criança e do adolescente. Para crianças, a lei prevê consentimento específico e destacado de um dos pais ou responsável.", "criança menor adolescente pais escola"),
("15", "Fim do tratamento", "O tratamento termina quando a finalidade é alcançada, o prazo acaba, o titular revoga o consentimento ou a autoridade nacional determina.", "prazo guarda término retenção indeterminado"),
("16", "Eliminação dos dados", "Terminado o tratamento, os dados devem ser eliminados, salvo para cumprir obrigação legal, pesquisa, transferência regular a terceiro ou uso exclusivo do controlador com dados anonimizados.", "apagar eliminar excluir dados guardar depois do contrato"),
("17", "Titularidade dos dados", "Toda pessoa natural é titular de seus dados, com garantia de liberdade, intimidade e privacidade.", "dono dos dados titular"),
("18", "Direitos do titular", "O titular pode pedir confirmação do tratamento, acesso, correção, anonimização ou eliminação do excesso, portabilidade, informação sobre compartilhamento e revogação do consentimento.", "acesso correção exclusão portabilidade revogação pedir dados"),
("19", "Prazo de resposta ao titular", "A confirmação ou o acesso é dado de imediato, em formato simplificado, ou por declaração completa em até 15 dias.", "quinze dias resposta pedido acesso"),
("20", "Decisões automatizadas", "O titular pode pedir revisão de decisões tomadas só por tratamento automatizado que afetem seus interesses, como perfil de crédito ou de consumo.", "algoritmo score inteligência artificial crédito automático"),
("33", "Transferência internacional", "Enviar dados para outro país só é permitido nas hipóteses da lei, como país com proteção adequada, garantias contratuais ou consentimento específico e destacado.", "exterior nuvem internacional servidor estrangeiro"),
("37", "Registro das operações", "Controlador e operador devem manter registro das operações de tratamento que realizam.", "registro inventário dados"),
("39", "Papel do operador", "O operador trata os dados conforme as instruções do controlador, que verifica o cumprimento.", "operador fornecedor terceirizado instruções"),
("41", "Encarregado (DPO)", "O controlador indica um encarregado e divulga publicamente sua identidade e contato. A autoridade nacional pode dispensar a indicação em alguns casos.", "encarregado DPO contato canal"),
("42", "Dever de indenizar", "Quem causa dano ao tratar dados em violação à lei deve repará-lo. Há casos de responsabilidade solidária entre operador e controlador.", "indenização vazamento dano moral responsabilidade"),
("44", "Tratamento irregular", "O tratamento é irregular quando descumpre a lei ou não oferece a segurança que o titular pode esperar.", "irregular segurança insuficiente"),
("46", "Segurança dos dados", "Os agentes devem adotar medidas técnicas e administrativas contra acesso não autorizado, perda, alteração ou divulgação indevida.", "segurança proteção vazamento medidas técnicas senha"),
("48", "Comunicação de incidente", "Incidente que possa causar risco ou dano relevante deve ser comunicado à autoridade nacional e ao titular.", "vazamento incidente comunicar ANPD"),
("52", "Sanções", "A autoridade nacional pode advertir, multar em até 2% do faturamento no Brasil, com teto de R$ 50 milhões por infração, publicizar a infração e bloquear ou eliminar dados.", "multa sanção penalidade ANPD"),
]

INQ = [
("1", "Quais locações a lei cobre", "A lei rege a locação de imóvel urbano. Ficam fora, entre outras, vagas autônomas de garagem, espaços publicitários, apart-hotéis e arrendamento mercantil.", "aluguel imóvel urbano garagem apart-hotel"),
("4", "Devolução antecipada e multa", "Durante o prazo, o locador não pode retomar o imóvel. O locatário pode devolvê-lo pagando a multa combinada de forma proporcional ao período restante. Fica dispensado se for transferido pelo empregador e avisar com 30 dias.", "multa rescisória proporcional sair antes devolver imóvel transferência trabalho"),
("5", "Só o despejo retoma o imóvel", "Qualquer que seja o motivo, a retomada pelo locador depende de ação judicial de despejo.", "despejo trocar fechadura expulsar inquilino cortar água luz"),
("6", "Aviso prévio do locatário", "Na locação por prazo indeterminado, o locatário pode encerrar o contrato avisando por escrito com pelo menos 30 dias.", "aviso prévio trinta dias sair prazo indeterminado"),
("8", "Venda do imóvel alugado", "Quem compra o imóvel pode encerrar a locação com 90 dias para desocupação, salvo se o prazo for determinado e houver cláusula de vigência averbada na matrícula.", "vendeu imóvel novo dono cláusula de vigência"),
("9", "Fim da locação", "A locação pode terminar por acordo, infração legal ou contratual, falta de pagamento ou reparos urgentes determinados pelo Poder Público.", "rescisão falta de pagamento infração"),
("13", "Sublocação e cessão", "Ceder, sublocar ou emprestar o imóvel depende de consentimento prévio e escrito do locador.", "sublocar emprestar ceder Airbnb"),
("17", "Valor do aluguel", "O aluguel é livre, mas não pode ser fixado em moeda estrangeira nem vinculado ao câmbio ou ao salário mínimo. Nas locações residenciais, o reajuste segue a legislação específica.", "salário mínimo dólar valor reajuste índice IGP-M IPCA"),
("18", "Mudança combinada do aluguel", "As partes podem, de comum acordo, fixar novo valor ou alterar a cláusula de reajuste.", "aumento aluguel acordo reajuste"),
("19", "Revisão judicial do aluguel", "Sem acordo, após três anos do contrato ou do último ajuste, qualquer parte pode pedir revisão judicial ao preço de mercado.", "revisional três anos mercado"),
("20", "Aluguel antecipado", "O locador não pode exigir pagamento antecipado do aluguel, salvo na locação sem garantia e na de temporada.", "aluguel adiantado antecipado"),
("22", "Deveres do locador", "O locador deve entregar o imóvel em condições de uso, garantir o uso pacífico, responder por defeitos anteriores, fornecer descrição do estado se pedida, dar recibo, pagar taxas de administração e intermediação e pagar despesas extraordinárias de condomínio. Impostos e taxas do imóvel também, salvo disposição expressa no contrato.", "locador proprietário vistoria infiltração IPTU taxa imobiliária despesas extraordinárias fundo de reserva recibo"),
("23", "Deveres do locatário", "O locatário deve pagar em dia, cuidar do imóvel, devolvê-lo no estado recebido salvo desgaste normal, comunicar danos, não modificar sem consentimento, pagar consumo e despesas ordinárias e permitir vistoria combinada previamente.", "inquilino pintura desgaste vistoria visita condomínio ordinárias"),
("26", "Reparos urgentes", "O locatário deve consentir com reparos urgentes. Se durarem mais de 10 dias, tem abatimento proporcional; mais de 30 dias, pode desfazer o contrato.", "obra reparo urgente abatimento"),
("27", "Preferência na compra", "Na venda do imóvel, o locatário tem preferência em igualdade de condições e deve ser comunicado do negócio.", "preferência compra venda imóvel inquilino"),
("35", "Benfeitorias", "Salvo disposição expressa em contrário, as benfeitorias necessárias são indenizáveis e as úteis também, se autorizadas, com direito de retenção.", "benfeitorias obra reforma indenização retenção"),
("37", "Garantias da locação", "O locador pode exigir caução, fiança, seguro de fiança ou cessão fiduciária de quotas de fundo. É nula a exigência de mais de uma modalidade no mesmo contrato.", "fiador caução seguro fiança duas garantias depósito"),
("38", "Limite da caução", "A caução em dinheiro não pode passar de três meses de aluguel e deve ser depositada em poupança, com os rendimentos revertidos ao locatário no levantamento.", "caução depósito três meses quatro aluguéis poupança"),
("39", "Duração da garantia", "Salvo disposição contratual em contrário, a garantia vale até a devolução efetiva do imóvel, mesmo que a locação se prorrogue.", "fiador prorrogação até entrega das chaves"),
("40", "Troca da garantia", "O locador pode exigir novo fiador ou nova garantia em casos como morte, insolvência ou exoneração do fiador.", "novo fiador substituição"),
("42", "Locação sem garantia", "Se não houver garantia, o locador pode cobrar o aluguel até o sexto dia útil do mês que está começando.", "sem garantia antecipado sexto dia útil"),
("43", "Contravenções do locador", "É contravenção exigir valor além do aluguel e encargos permitidos, exigir mais de uma garantia no mesmo contrato ou cobrar aluguel antecipado fora das exceções.", "luvas taxa extra duas garantias antecipado contravenção"),
("45", "Cláusulas nulas", "São nulas as cláusulas que contrariem os objetivos da lei, em especial as que afastam a prorrogação legal ou o direito à renovação.", "cláusula nula renúncia prorrogação renovação"),
("46", "Contrato residencial de 30 meses ou mais", "No contrato escrito de 30 meses ou mais, a locação termina no fim do prazo, sem aviso. Se o locatário fica mais de 30 dias sem oposição, prorroga-se por prazo indeterminado.", "trinta meses prazo residencial denúncia vazia"),
("47", "Contrato residencial de menos de 30 meses", "Com prazo menor que 30 meses, a locação se prorroga automaticamente, e o locador só retoma o imóvel nas hipóteses legais, como uso próprio, ou após cinco anos de vigência ininterrupta.", "doze meses um ano prazo curto uso próprio retomada"),
("48", "Locação por temporada", "Temporada é a locação para residência temporária por até 90 dias, como lazer, curso, saúde ou obras.", "temporada férias praia noventa dias"),
("49", "Pagamento na temporada", "Na temporada, o locador pode receber de uma vez e antecipadamente os aluguéis e encargos e exigir uma das garantias.", "temporada antecipado garantia"),
("51", "Renovação do aluguel comercial", "No imóvel comercial, há direito à renovação se o contrato for escrito e com prazo determinado, somar cinco anos e o locatário explorar o mesmo ramo há três anos.", "comercial loja ponto renovatória cinco anos"),
("54-A", "Construção sob medida", "Na locação comercial de imóvel construído ou reformado para o locatário, valem as condições combinadas. A multa por saída antecipada não passa da soma dos aluguéis restantes.", "built to suit sob medida comercial"),
("56", "Locação comercial com prazo", "Na locação não residencial, o contrato com prazo termina na data prevista, sem aviso. Após 30 dias sem oposição, prorroga-se sem prazo determinado.", "comercial fim do prazo"),
("58", "Foro da locação", "Nas ações de locação, o foro é o do lugar do imóvel, salvo se o contrato escolher outro.", "foro eleição comarca processo locação"),
]

def artigos():
    saida = []
    for sigla, itens in (("CDC", CDC), ("LGPD", LGPD), ("INQ", INQ)):
        for art, titulo, resumo, chaves in itens:
            saida.append({"id": f"{sigla}-{art}", "lei": sigla, "artigo": art, "titulo": titulo,
                          "resumo": resumo, "chaves": chaves, "literal": ""})
    return saida
