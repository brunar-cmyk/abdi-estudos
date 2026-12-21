"""Unidades de reforço (Licitações/Convênios e Raciocínio Lógico), criadas após a prova de 20/12/2026.
Questões originais, escritas só com fatos que já constam das lições do app (Regulamentos da ABDI).
As respostas de Raciocínio Lógico são provadas por cálculo antes de gerar o JSON.
Uso: python3 tools/authoring/reforco.py"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import Q, L, escrever

RL = "Regulamento de Licitações e Contratos da ABDI"
RC = "Regulamento de Convênios da ABDI"

# ---------------------------------------------------------------- Licitações e convênios
lic1 = L("lr-l1", "Modalidades, limites, dispensa e inexigibilidade", 9, [
    "Modalidades (art. 6º): concorrência, convite, concurso, leilão, pregão e diálogo competitivo. Leilão é venda de bens a quem der o maior lance, igual ou superior ao valor da avaliação. Concurso escolhe trabalho técnico, científico ou artístico.",
    "Convite: interessados do ramo, escolhidos e convidados em número mínimo de cinco, com antecedência de pelo menos três dias, com o instrumento publicado no DOU e no sítio da ABDI.",
    "Limites (art. 7º): compras e demais serviços, dispensa até R$ 80.000,00 e convite até R$ 760.000,00. Obras e serviços de engenharia, dispensa até R$ 150.000,00 e convite até R$ 2.200.000,00. Acima disso, concorrência.",
    "Avisos publicados com antecedência mínima de 10 dias para concorrência, concurso e leilão e de 5 dias para o pregão (art. 6º, § 1º).",
    "Inexigibilidade (art. 11) é inviabilidade de competição: fornecedor exclusivo, impulsionamento de conteúdo e postagens patrocinadas em redes sociais, assinaturas de periódicos, serviços técnicos especializados com notória especialização, profissional do setor artístico, feiras e eventos da atividade-fim.",
    "Dispensa (art. 10) é diferente: valor, licitação deserta ou fracassada, calamidade, emergência, imóvel com avaliação, gêneros perecíveis, instrutoria e cursos de empregados. Dispensas (exceto as por valor) e inexigibilidades exigem justificativa circunstanciada e ratificação da autoridade (art. 12).",
], [
    ("Leilão x concurso", "Leilão vende bens pelo maior lance. Concurso escolhe trabalho técnico, científico ou artístico."),
    ("Convite: números", "Mínimo de cinco convidados, três dias de antecedência, publicado no DOU e no sítio da ABDI."),
    ("Dispensa x inexigibilidade", "Dispensa: a competição seria possível, mas a lei libera. Inexigibilidade: a competição é inviável."),
], [
    Q("Uma entidade quer vender bens inservíveis da ABDI a quem oferecer o maior lance, desde que igual ou superior ao valor de avaliação. Segundo o regulamento, a modalidade adequada é o",
      "leilão.", ["concurso.", "pregão.", "convite.", "diálogo competitivo."],
      "Leilão é a modalidade de venda de bens ao maior lance, igual ou superior à avaliação. Concurso escolhe trabalho técnico, científico ou artístico.", f"{RL}, art. 6º"),
    Q("No convite, a ABDI escolhe e convida interessados do ramo do objeto. O regulamento exige, no mínimo,",
      "cinco convidados, com antecedência de pelo menos três dias.", ["três convidados, com antecedência de cinco dias.", "dois convidados, com antecedência de dez dias.", "cinco convidados, com antecedência de dez dias.", "três convidados, com antecedência de três dias."],
      "O convite exige no mínimo cinco convidados, com antecedência mínima de três dias, e publicação no DOU e no sítio da ABDI para permitir a entrada de outros interessados.", f"{RL}, art. 6º"),
    Q("Para compras e demais serviços, o limite de valor até o qual cabe a modalidade convite, segundo o regulamento, é de",
      "R$ 760.000,00.", ["R$ 80.000,00.", "R$ 150.000,00.", "R$ 2.200.000,00.", "R$ 1.500.000,00."],
      "Compras e demais serviços: dispensa até R$ 80.000,00, convite até R$ 760.000,00 e concorrência acima disso. R$ 2.200.000,00 é o limite do convite para obras e engenharia.", f"{RL}, art. 7º, II"),
    Q("Qual das situações a seguir configura inexigibilidade de licitação, e não dispensa?",
      "Contratação de assinaturas de jornais, revistas e periódicos.", ["Contratação em situação de calamidade pública.", "Compra de gêneros perecíveis.", "Contratação de instrutoria em curso de aperfeiçoamento de empregados.", "Nova contratação após licitação deserta há menos de um ano."],
      "Assinaturas de periódicos estão no rol de inexigibilidade (art. 11). Calamidade, perecíveis, instrutoria e licitação deserta estão entre as hipóteses de dispensa (art. 10).", f"{RL}, arts. 10 e 11"),
    Q("A respeito da justificativa e da ratificação das contratações diretas, o regulamento determina que devem ser circunstanciadamente justificadas pela área técnica e ratificadas pela autoridade competente",
      "as inexigibilidades e as dispensas, exceto as dispensas por valor.", ["somente as inexigibilidades.", "somente as dispensas por valor.", "todas as dispensas, inclusive as por valor, e nenhuma inexigibilidade.", "nenhuma delas, pois a contratação direta dispensa formalização."],
      "O art. 12 exige justificativa, inclusive quanto ao preço, e ratificação para as inexigibilidades e as dispensas que não sejam por valor.", f"{RL}, art. 12"),
    Q("O aviso com o resumo do instrumento convocatório do pregão deve ser publicado com antecedência mínima de",
      "cinco dias.", ["dois dias.", "dez dias.", "quinze dias.", "trinta dias."],
      "Concorrência, concurso e leilão exigem 10 dias. O pregão exige 5 dias (art. 6º, § 1º).", f"{RL}, art. 6º, § 1º"),
])

lic2 = L("lr-l2", "Habilitação, impugnação, recursos e contratos", 9, [
    "Habilitação (art. 13) tem quatro blocos: jurídica (ato constitutivo, estatuto ou contrato social em vigor, registrado), qualificação técnica, qualificação econômico-financeira e regularidade fiscal.",
    "Qualificação econômico-financeira: balanço patrimonial e demonstrações do último exercício, certidão negativa de falência, garantia de proposta e capital mínimo.",
    "Regularidade fiscal: CPF ou CNPJ, Fazendas federal, estadual e municipal, Seguridade Social, FGTS e declaração sobre menores de idade.",
    "O ato convocatório pode ser impugnado até dois dias antes da data de recebimento das propostas. Sem impugnação, o direito de questioná-lo fica precluso (art. 14, § 3º).",
    "Recursos têm efeito suspensivo e cabem da decisão que declara o vencedor: cinco dias, e dois dias no convite e no pregão, julgados em até 10 dias. Prazos contam-se em dias úteis (art. 62).",
    "Contratos têm prazo determinado, no máximo 60 meses incluindo prorrogações (art. 52). A subcontratação é vedada com licitante que participou do procedimento (art. 54).",
], [
    ("Habilitação jurídica", "Ato constitutivo, estatuto ou contrato social em vigor, devidamente registrado."),
    ("Prazo do recurso no pregão", "Dois dias úteis, com efeito suspensivo."),
    ("Prazo máximo de contrato", "60 meses, incluindo as prorrogações."),
], [
    Q("Para comprovar a habilitação jurídica, a entidade interessada poderá ter de apresentar",
      "ato constitutivo, estatuto ou contrato social em vigor, devidamente registrado.", ["certidão negativa de falência.", "prova de regularidade com as Fazendas federal, estadual e municipal.", "balanço patrimonial do último exercício.", "atestado de capacidade técnica."],
      "Ato constitutivo, estatuto ou contrato social é habilitação jurídica. Falência e balanço são econômico-financeiros, Fazendas é regularidade fiscal e atestado é qualificação técnica.", f"{RL}, art. 13"),
    Q("Entre os documentos a seguir, o que integra a qualificação econômico-financeira é a",
      "certidão negativa de falência.", ["prova de regularidade com o FGTS.", "inscrição no CNPJ.", "declaração sobre menores de idade.", "cópia do contrato social registrado."],
      "A certidão negativa de falência é econômico-financeira. FGTS, CNPJ e declaração sobre menores são regularidade fiscal, e o contrato social é habilitação jurídica.", f"{RL}, art. 13"),
    Q("Nos contratos da ABDI, a subcontratação é expressamente vedada com",
      "licitante que participou do procedimento licitatório.", ["empresas de pequeno porte.", "empresas sediadas fora do Distrito Federal.", "empresas contratadas pela ABDI nos últimos cinco anos.", "entidades que não participaram da licitação."],
      "O regulamento veda a subcontratação com licitante que tenha participado do procedimento. As demais hipóteses não aparecem como vedação.", f"{RL}, art. 54"),
    Q("O prazo máximo de um contrato da ABDI, incluindo as prorrogações, é de",
      "60 meses.", ["12 meses.", "24 meses.", "48 meses.", "120 meses."],
      "Os contratos têm prazo determinado, não superior a 60 meses, incluindo prorrogações.", f"{RL}, art. 52, parágrafo único"),
    Q("A impugnação ao ato convocatório pode ser apresentada até",
      "dois dias antes da data fixada para o recebimento das propostas.", ["cinco dias depois da abertura das propostas.", "dez dias antes da data da homologação.", "o dia da homologação.", "a data da assinatura do contrato."],
      "Passado o prazo de dois dias antes do recebimento das propostas, o direito de questionar o ato convocatório fica precluso.", f"{RL}, art. 14, § 3º"),
    Q("No pregão, o prazo para interpor recurso contra a decisão que declara o licitante vencedor é de",
      "dois dias, contados em dias úteis.", ["cinco dias úteis.", "dez dias corridos.", "três dias corridos.", "quarenta e oito horas corridas."],
      "O prazo geral é de cinco dias, reduzido a dois no convite e no pregão, e os prazos contam-se em dias úteis.", f"{RL}, arts. 19 e 62"),
])

lic3 = L("lr-l3", "Convênios: tipos, contrapartida e vedações", 9, [
    "Convênio é o instrumento para executar objeto de interesse recíproco, em mútua cooperação, com transferência de recursos financeiros ao partícipe que se responsabiliza pela execução (art. 2º, I).",
    "Três tipos: cooperação técnica e financeira (projeto, atividade, estudo ou aquisição de bens), pesquisa, desenvolvimento ou inovação (PDI) e patrocínio (apoio financeiro subsidiário e secundário a projetos de terceiros que divulguem a imagem e a missão da ABDI).",
    "Contrapartida financeira é em moeda corrente. Contrapartida econômica é em serviços, recursos materiais, patrimoniais ou humanos mensuráveis economicamente.",
    "A contrapartida do convenente é de no mínimo 10% do valor total do convênio (art. 6º).",
    "Os recursos ficam em conta específica e exclusiva. Os rendimentos de aplicação não contam como contrapartida (art. 11).",
    "Vedações (art. 13): despesas fora do plano de trabalho, multas, juros e correção monetária, taxa de administração ao convenente, pessoal permanente, presentes (exceto brindes) e pagamento a parentes de dirigentes até o terceiro grau.",
], [
    ("Contrapartida econômica", "Serviços, recursos materiais, patrimoniais ou humanos mensuráveis economicamente, sem moeda corrente."),
    ("Contrapartida mínima", "10% do valor total do convênio."),
    ("Convênio de patrocínio", "Apoio financeiro subsidiário e secundário a projetos de terceiros que divulguem a imagem e a missão da ABDI."),
], [
    Q("A ABDI firmou convênio para que um parceiro execute um estudo, com repasse de recursos financeiros. O tipo de convênio adequado é o de",
      "cooperação técnica e financeira.", ["pesquisa, desenvolvimento ou inovação.", "patrocínio.", "gestão compartilhada.", "fomento direto."],
      "Cooperação técnica e financeira abrange projeto, atividade, estudo ou aquisição de bens. PDI e patrocínio têm finalidades próprias.", f"{RC}, art. 2º"),
    Q("Uma universidade convenente cedeu horas de pesquisadores e o uso de laboratório próprio, valorados economicamente, sem depositar dinheiro. Essa contrapartida é",
      "econômica.", ["financeira.", "pecuniária.", "patrimonial e financeira.", "apenas simbólica, sem efeito no mínimo exigido."],
      "Serviços, recursos materiais, patrimoniais e humanos mensuráveis, sem moeda corrente, são contrapartida econômica. Contrapartida financeira é em moeda corrente.", f"{RC}, art. 2º"),
    Q("A contrapartida mínima, econômica ou financeira, exigida do convenente é de",
      "10% do valor total do convênio.", ["1% do valor total do convênio.", "5% do valor total do convênio.", "15% do valor total do convênio.", "25% do valor total do convênio."],
      "O art. 6º fixa o mínimo de 10% do valor total. Os 15% do art. 13, § 2º, são o teto de despesas operacionais e administrativas em certos convênios.", f"{RC}, art. 6º"),
    Q("O convênio de patrocínio se caracteriza por",
      "apoio financeiro subsidiário e secundário a projetos de terceiros que contribuam para divulgar a imagem e a missão da ABDI.", ["execução de pesquisa em parceria com instituição científica.", "transferência integral dos recursos sem plano de trabalho.", "contratação de serviços mediante licitação.", "cessão de empregados da ABDI ao convenente."],
      "O patrocínio é apoio financeiro subsidiário e secundário a projetos de terceiros, voltado a divulgar a imagem e a missão da ABDI.", f"{RC}, art. 2º"),
    Q("Sobre os recursos transferidos pela ABDI ao convenente, é correto afirmar que",
      "ficam em conta corrente específica e exclusiva, e os rendimentos de aplicação não contam como contrapartida.", ["podem ser mantidos na conta geral do convenente até o uso.", "os rendimentos de aplicação contam como contrapartida financeira.", "devem ser aplicados em ações de renda variável enquanto não usados.", "ficam em conta da ABDI até a prestação de contas."],
      "A conta é específica e exclusiva (art. 11). Enquanto não usados, os recursos vão a fundo de renda fixa, poupança ou CDB, e os rendimentos não contam como contrapartida.", f"{RC}, art. 11"),
    Q("Entre as despesas a seguir, a que é vedada ao convenente com recursos do convênio é",
      "taxa de administração paga ao próprio convenente.", ["despesa prevista no plano de trabalho, com cotações prévias de preços.", "aquisição de brindes.", "aplicação financeira de curto prazo dos recursos ainda não usados.", "despesa dentro da vigência do convênio, conforme o plano de trabalho."],
      "O art. 13 veda taxas de administração ao convenente, multas, juros, correção monetária e outras despesas. Brindes são exceção à vedação de presentes.", f"{RC}, art. 13"),
])

escrever("u-inst-licitacoes-reforco", "Reforço: licitações, contratos e convênios (pós-prova)", "Institucionais", "lic",
         ["inst-03"], [lic1, lic2, lic3], semente=3)


# ---------------------------------------------------------------- Raciocínio lógico
def val(f, *args):
    return f(*args)


def todas(n):
    return list(itertools.product([True, False], repeat=n))


imp = lambda a, b: (not a) or b

# provas por cálculo
# 1) p ou não q é verdadeira em 3 das 4 combinações
assert sum(1 for p, q in todas(2) if p or not q) == 3
# 2) única verdadeira com p=F, q=V
p, q = False, True
cand = {"p e q": p and q, "p se e somente se q": p == q, "se q então p": imp(q, p), "p ou não q": p or (not q), "não p e q": (not p) and q}
assert [k for k, v in cand.items() if v] == ["não p e q"]
# 3) condicional falsa só com p V e q F
assert [(a, b) for a, b in todas(2) if not imp(a, b)] == [(True, False)]
# 4) p e (q ou r): 3 linhas
assert sum(1 for p, q, r in todas(3) if p and (q or r)) == 3
# 5) tautologia
assert all((p or not p) for p, in todas(1)) and not all(imp(p, not p) for p, in todas(1)) and not any(p == (not p) for p, in todas(1))
# 6) De Morgan
assert all((not (p or q)) == ((not p) and (not q)) for p, q in todas(2))
# contrapositiva e negação do condicional
assert all(imp(p, q) == imp(not q, not p) for p, q in todas(2))
assert all((not imp(p, q)) == (p and not q) for p, q in todas(2))
assert not all(imp(p, q) == imp(q, p) for p, q in todas(2))
assert not all(imp(p, q) == imp(not p, not q) for p, q in todas(2))
# silogismo: todo A é B; nenhum B é C; alguns D são C. Conclui: algum D não é A (testado por modelos pequenos)
def sub(U):
    for r in range(len(U) + 1):
        for c in itertools.combinations(U, r):
            yield set(c)

U = range(4)
conc_ok = {"algum D nao e A": True, "nenhum D e A": True, "algum D e B": True, "todo C e D": True}
for A in sub(U):
    for B in sub(U):
        if not A <= B:
            continue
        for C in sub(U):
            if B & C:
                continue
            for D in sub(U):
                if not (D & C):
                    continue
                conc_ok["algum D nao e A"] &= bool(D - A)
                conc_ok["nenhum D e A"] &= not (D & A)
                conc_ok["algum D e B"] &= bool(D & B)
                conc_ok["todo C e D"] &= C <= D
assert conc_ok == {"algum D nao e A": True, "nenhum D e A": False, "algum D e B": False, "todo C e D": False}, conc_ok
# conjuntos
tot, a, b, ab = 120, 70, 55, 20
assert tot - (a + b - ab) == 15 and (a - ab) + (b - ab) == 85
# piso
assert (840 // 30) * (510 // 30) == 476 and round(8.4 * 5.1 / 0.3) == 143 and round(8.4 * 5.1 / 0.03) == 1428
# perímetro
Lg = 8
assert 2 * (Lg + Lg + 3) == 38 and Lg * (Lg + 3) == 88
# matriz
A = [[1, 2], [3, 4]]
B = [[0, 1], [1, 0]]
AB = [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
assert AB == [[2, 1], [4, 3]] and AB[1][1] == 3
# vagas
assert 150 * 3 // 5 == 90 and (150 - 90) * 20 // 100 == 12

rl1 = L("rr-l1", "Negações, condicionais e argumentos", 9, [
    "Negação de 'todo A é B': 'algum A não é B'. Negação de 'nenhum A é B': 'algum A é B'. Negação de 'algum A é B': 'nenhum A é B'.",
    "Atenção ao 'pelo menos um': 'todos concluíram pelo menos um curso' tem como negação 'algum não concluiu nenhum curso'.",
    "Condicional 'se p então q' só é falsa com p verdadeira e q falsa. Equivale à contrapositiva 'se não q então não p'. Não equivale à recíproca nem à inversa.",
    "Negação do condicional: 'p e não q'.",
    "Teste de regra 'se p então q' (problema das cartas): vire apenas a carta com p verdadeiro e a carta com q falso. As outras não podem violar a regra.",
    "Silogismos: 'todo A é B', 'nenhum B é C', 'alguns D são C' permitem concluir 'algum D não é A'. Teste cada conclusão por diagramas, aceitando só a que vale em todos os casos.",
], [
    ("Negação de 'todos'", "Algum não. Negação de 'nenhum': algum sim."),
    ("Negação de se p então q", "p e não q."),
    ("Contrapositiva", "Se p então q equivale a se não q então não p."),
], [
    Q("Considere a afirmação: 'Todos os candidatos da lista foram aprovados em pelo menos uma etapa.' Uma negação lógica dela é:",
      "Existe candidato da lista que não foi aprovado em nenhuma etapa.", ["Nenhum candidato da lista foi aprovado em alguma etapa.", "Todos os candidatos da lista foram reprovados em todas as etapas.", "Existe candidato da lista aprovado em todas as etapas.", "Nem todos os candidatos da lista foram aprovados em todas as etapas."],
      "Negar 'todos ... pelo menos uma' dá 'algum ... nenhuma'. As demais opções não são a negação exata.", "Lógica de primeira ordem: negação de quantificadores"),
    Q("A negação de 'Nenhum processo da pauta foi arquivado' é:",
      "Algum processo da pauta foi arquivado.", ["Todos os processos da pauta foram arquivados.", "Algum processo da pauta não foi arquivado.", "Nenhum processo da pauta deixou de ser arquivado.", "Todos os processos da pauta deixaram de ser arquivados."],
      "A negação de 'nenhum' é 'algum'. Dizer 'todos foram arquivados' é mais forte que o necessário.", "Lógica de primeira ordem: negação de quantificadores"),
    Q("Uma regra diz: 'Toda proposta aprovada tem parecer jurídico.' Quatro pastas foram colocadas sobre a mesa. Em uma face aparece se a proposta foi aprovada e na outra se tem parecer. Estão visíveis: pasta 1, aprovada. Pasta 2, não aprovada. Pasta 3, com parecer. Pasta 4, sem parecer. Para verificar se a regra foi cumprida, é necessário virar",
      "as pastas 1 e 4, apenas.", ["as pastas 1 e 3, apenas.", "as pastas 2 e 3, apenas.", "a pasta 1, apenas.", "as pastas 2 e 4, apenas."],
      "A regra 'aprovada então com parecer' só é violada por proposta aprovada sem parecer. Basta virar a aprovada, para ver se tem parecer, e a sem parecer, para ver se foi aprovada.", "Raciocínio lógico: teste de condicional"),
    Q("Sabe-se que: I. Todo relatório auditado foi enviado ao conselho. II. Nenhum relatório enviado ao conselho está pendente. III. Alguns relatórios de marketing estão pendentes. É correto concluir que",
      "algum relatório de marketing não foi auditado.", ["nenhum relatório de marketing foi auditado.", "todo relatório pendente é de marketing.", "algum relatório de marketing foi enviado ao conselho.", "todo relatório não auditado está pendente."],
      "Os pendentes de marketing não foram enviados ao conselho, logo não são auditados. As outras conclusões podem ser falsas em algum caso possível.", "Silogismos categóricos"),
    Q("Considere: 'Se a reunião for presencial, então a ata será assinada.' Uma proposição equivalente a ela é:",
      "Se a ata não foi assinada, então a reunião não foi presencial.", ["Se a ata foi assinada, então a reunião foi presencial.", "Se a reunião não foi presencial, então a ata não foi assinada.", "A reunião foi presencial e a ata foi assinada.", "A reunião não foi presencial e a ata foi assinada."],
      "A contrapositiva de 'p então q' é 'não q então não p'. A recíproca e a inversa não são equivalentes.", "Equivalências lógicas"),
    Q("A negação de 'Se o edital é publicado, então há inscrições abertas' é:",
      "O edital é publicado e não há inscrições abertas.", ["Se o edital não é publicado, então não há inscrições abertas.", "O edital não é publicado e há inscrições abertas.", "Se há inscrições abertas, então o edital é publicado.", "O edital não é publicado ou não há inscrições abertas."],
      "O condicional só é falso com p verdadeira e q falsa, por isso sua negação é 'p e não q'.", "Negação de proposições compostas"),
])

rl2 = L("rr-l2", "Tabelas-verdade e equivalências", 8, [
    "'p ou q' (inclusivo) é falso só quando p e q são falsos. 'p e q' é verdadeiro só quando ambos são verdadeiros.",
    "Condicional 'p então q': falso só com p verdadeiro e q falso. Bicondicional: verdadeiro quando p e q têm o mesmo valor.",
    "Com n proposições simples, a tabela tem 2 elevado a n linhas: 4 com duas proposições e 8 com três.",
    "Tautologia é sempre verdadeira (ex.: 'p ou não p'). Contradição é sempre falsa (ex.: 'p e não p').",
    "De Morgan: não (p ou q) equivale a (não p) e (não q). Não (p e q) equivale a (não p) ou (não q).",
    "Em tabelas, preencha coluna a coluna (p, q, não q, e só depois a composta) e conte as linhas V.",
], [
    ("Condicional falso", "Só quando p é V e q é F."),
    ("De Morgan", "não(p ou q) = não p e não q. não(p e q) = não p ou não q."),
    ("Tautologia", "Proposição verdadeira em todas as linhas, como p ou não p."),
], [
    Q("Em quantas das quatro combinações de valores de p e q a proposição 'p ou não q' é verdadeira?",
      "3.", ["0.", "1.", "2.", "4."],
      "Só é falsa com p falsa e q verdadeira. Nas outras três linhas é verdadeira.", "Tabela-verdade"),
    Q("A proposição 'Se a verba foi liberada, então o projeto começou' é falsa. Logo,",
      "a verba foi liberada e o projeto não começou.", ["a verba não foi liberada e o projeto começou.", "a verba não foi liberada e o projeto não começou.", "a verba foi liberada e o projeto começou.", "nada se pode concluir sobre a liberação da verba."],
      "O condicional só é falso com antecedente verdadeiro e consequente falso.", "Condicional"),
    Q("Sabendo que p é falsa e q é verdadeira, a única proposição verdadeira entre as seguintes é:",
      "não p e q.", ["p e q.", "p se e somente se q.", "se q então p.", "p ou não q."],
      "Com p falsa e q verdadeira, 'não p e q' é verdadeira. As demais resultam em falso.", "Tabela-verdade"),
    Q("Na tabela-verdade de 'p e (q ou r)', com oito linhas, a proposição é verdadeira em quantas linhas?",
      "3.", ["1.", "2.", "4.", "5."],
      "É preciso p verdadeira e q ou r verdadeira. Com p verdadeira há três combinações de q e r com pelo menos uma verdadeira.", "Tabela-verdade"),
    Q("Entre as proposições a seguir, a que é uma tautologia é:",
      "p ou não p.", ["p e não p.", "se p então não p.", "p se e somente se não p.", "não p e p."],
      "'p ou não p' é verdadeira em qualquer linha. 'Se p então não p' é falsa quando p é verdadeira.", "Tautologias e contradições"),
    Q("Uma equivalência da frase 'Não é verdade que o processo foi aprovado ou foi arquivado' é:",
      "O processo não foi aprovado e não foi arquivado.", ["O processo não foi aprovado ou não foi arquivado.", "O processo foi aprovado e não foi arquivado.", "O processo não foi aprovado e foi arquivado.", "Se o processo foi aprovado, então não foi arquivado."],
      "De Morgan: a negação de uma disjunção é a conjunção das negações.", "Leis de De Morgan"),
])

rl3 = L("rr-l3", "Contagem, áreas, conjuntos e matrizes", 9, [
    "Piso com placas: converta tudo para a mesma unidade e divida cada lado. Um lado de 8,4 m com placas de 30 cm dá 840 ÷ 30 = 28 placas. Dividir áreas só funciona com a área de uma placa (0,09 m²).",
    "Conjuntos: união = A + B menos a interseção. Quem não está em nenhum conjunto = total menos a união. 'Apenas A' = A menos a interseção.",
    "Retângulo: perímetro = 2 vezes (comprimento + largura). Área = comprimento vezes largura.",
    "Matrizes: no produto AB, o elemento da linha i e coluna j é a soma dos produtos da linha i de A pela coluna j de B. A ordem importa: AB e BA costumam diferir.",
    "Porcentagens sucessivas: calcule a parte sobre o que restou, não sobre o total.",
    "Monte o problema por etapas, dê nome ao que se busca e confira o resultado voltando ao enunciado.",
], [
    ("Não está em nenhum conjunto", "Total menos (A + B menos interseção)."),
    ("Piso com placas", "Divida cada lado pelo lado da placa e multiplique os resultados."),
    ("Produto de matrizes", "Linha de A vezes coluna de B, somando os produtos."),
], [
    Q("O piso retangular de um auditório, com 8,4 m de comprimento e 5,1 m de largura, será coberto com placas quadradas de 30 cm de lado, sem cortes. O número de placas necessárias é",
      "476.", ["143.", "1.428.", "4.760.", "28."],
      "840 cm ÷ 30 = 28 placas no comprimento e 510 cm ÷ 30 = 17 na largura. 28 vezes 17 = 476. Dividir a área em m² por 0,3 é erro de unidade.", "Problemas geométricos"),
    Q("Em um grupo de 120 pessoas, 70 leem o jornal A, 55 leem o jornal B e 20 leem os dois. O número de pessoas que não leem nenhum dos dois é",
      "15.", ["5.", "20.", "35.", "45."],
      "A união é 70 + 55 menos 20 = 105. Os que não leem nenhum são 120 menos 105 = 15.", "Conjuntos e diagramas"),
    Q("No mesmo grupo de 120 pessoas, quantas leem exatamente um dos dois jornais?",
      "85.", ["105.", "125.", "65.", "50."],
      "Só A: 70 menos 20 = 50. Só B: 55 menos 20 = 35. Juntos: 85.", "Conjuntos e diagramas"),
    Q("Sejam as matrizes A = [[1, 2], [3, 4]] e B = [[0, 1], [1, 0]]. O elemento da segunda linha e segunda coluna da matriz AB é",
      "3.", ["1.", "2.", "4.", "0."],
      "Linha 2 de A é (3, 4) e coluna 2 de B é (1, 0). Produto: 3 vezes 1 mais 4 vezes 0 = 3.", "Matrizes"),
    Q("Um terreno retangular tem 38 m de perímetro, e o comprimento excede a largura em 3 m. A área do terreno é",
      "88 m².", ["64 m².", "80 m².", "96 m².", "104 m²."],
      "Com largura x e comprimento x + 3, 2(2x + 3) = 38 e x = 8. Os lados são 8 m e 11 m, e a área é 88 m².", "Problemas geométricos"),
    Q("Um edital oferece 150 vagas. Três quintos são de ampla concorrência e, das vagas restantes, 20% são reservadas a pessoas com deficiência. O número de vagas reservadas a pessoas com deficiência é",
      "12.", ["18.", "30.", "9.", "24."],
      "Ampla concorrência: 90. Restam 60 vagas, e 20% de 60 são 12.", "Problemas aritméticos"),
])

escrever("u-rl-reforco", "Reforço: raciocínio lógico (pós-prova)", "Gerais", "rl",
         ["rl-01", "rl-02", "rl-03", "rl-04", "rl-05"], [rl1, rl2, rl3], semente=1)
