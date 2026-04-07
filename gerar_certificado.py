
# > Cria ou Editar um arquivo word
from docx import Document

def substituir_paragrafo(paragrafo, marcador, valor):
    # > Junta todos os runs
    runs_unidos = ''.join(run.text for run in paragrafo.runs)
    
    # > Se o marcador não estiver em runs_reunidos
    if marcador not in runs_unidos:
        return
    
    # > Variavel novo_texto acessa runs_reunidos, e troca o marcador
    # dele @nome, @data, etc pelo valor 
    novo_texto = runs_unidos.replace(marcador, valor)

    # > Itera sobre cada indice, run enumerate()
    for indice, run in enumerate(paragrafo.runs):
        # > Atribui o valor apenas ao run[0]
        if indice == 0:
            run.text = novo_texto
        # > Atribui um valor de vazio para todos os outros runs
        else:
            run.text = ''

def gerar_certificado(nome, curso, instituicao, data_conclusao,
    carga_horaria, instrutor):

    # Dicionario com os marcadores que tem no certificado base para fazer
    # a substituicao economizando linhas de codigo
    
    dict_marcadores = {
        '@nome': nome,
        '@curso': curso,
        '@instituicao': instituicao,
        '@data': data_conclusao,
        '@horas': carga_horaria,
        '@instrutor': instrutor
    }

    # > Abre e armazena o arquivo word que é o certificado modelo
    arquivo_word = Document('Certificado Base/certificado-modelo.docx')

    # > Itera sobre cada paragrado do arquivo word
    for paragrafo in arquivo_word.paragraphs:
        # > Itera obre cada chave-valor do dicionario e repassa os valores pra função
        # fazer a substituição
        for marcador, valor in dict_marcadores.items():
            substituir_paragrafo(paragrafo, marcador, valor)

    # > Salva o arquivo word com o nome do aluno atual do arquivo excel 
    arquivo_word.save(f'Certificados Gerados/Certificado {dict_marcadores["@nome"]}.docx')