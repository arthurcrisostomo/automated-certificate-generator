
import artes
import validar_respostas
import gerar_certificado
import cores_titulos
import os
import time
    
def converter_data_extenso(data):
    """
    Essa funçao recebe a data no formato DD/MM/AAAA e converte
    para formato extenso
    """

    # Dicionario com a chave(MM) e valor(MM por extenso)
    datas = {
        '01': 'Janeiro',
        '02': 'Fevereiro',
        '03': 'Março',
        '04': 'Abril',
        '05': 'Maio',
        '06': 'Junho',
        '07': 'Julho',
        '08': 'Agosto',
        '09': 'Setembro',
        '10': 'Outubro',
        '11': 'Novembro',
        '12': 'Dezembro'
    }

    # Retorna uma lista separando a data por /
    data_lista = data.split('/')
    
    # Formata em data por extenso
    data_extenso = f"{data_lista[0]} de {datas[data_lista[1]]} de {data_lista[2]}"
    
    # Retorna a data por extenso
    return data_extenso

def repetir_input(status, mensagem, id_input, id_validacao):
    """
    Função que repete o input caso a resposta do usuario não atenda
    os requisitos

    status -> Boolenao
    mensagem -> Str(erro)
    id_input -> Str(Instituição ↬)
    id_validacao -> Str(instituicao)
    """
    
    # Dicionario com cada chave(id_validacao) e valor(funcao que valida as respostas)
    validacoes = {
        'nome': validar_respostas.validar_nome,
        'curso': validar_respostas.validar_curso,
        'instituicao': validar_respostas.validar_instituicao,
        'data_conclusao': validar_respostas.validar_data_conclusao,
        'carga_horaria': validar_respostas.validar_carga_horaria,
        'instrutor': validar_respostas.validar_instrutor
    }

    # Caso a resposta seja incorreta, printa a logo, mensagem de erro, input novamente e repassa
    # para a funcao validacoes[id_validacao](user_resposta) e atualiza o status e a mensagem com base na ultima
    # resposta do usuario, retorna a resposta caso a resposta não seja False
    while not status:
        artes.exibir_logo()
        print(mensagem)
        user_resposta = input(f'{cores_titulos.cor_branco_inicio}{id_input} ↬ {cores_titulos.cor_branco_fim}').title()
        status, mensagem = validacoes[id_validacao](user_resposta)
    return user_resposta
    
def main():

    while True:

        # Exibe a logo
        artes.exibir_logo()

        # Input | status de erro | mensagem de erro | Nome
        user_nome = input(f'{cores_titulos.cor_branco_inicio}Nome ↬ {cores_titulos.cor_branco_fim}').title()
        status, mensagem = validar_respostas.validar_nome(user_nome)
        if not status:
            user_nome = repetir_input(status, mensagem, 'Nome', 'nome')

        # Input | status de erro | mensagem de erro | Curso
        user_curso = input(f'{cores_titulos.cor_branco_inicio}Curso ↬ {cores_titulos.cor_branco_fim}').title()
        status, mensagem = validar_respostas.validar_curso(user_curso)
        if not status:
            user_curso = repetir_input(status, mensagem, 'Curso', 'curso')

        # Input | status de erro | mensagem de erro | Instituição
        user_instituicao = input(f'{cores_titulos.cor_branco_inicio}Instituição ↬ {cores_titulos.cor_branco_fim}').title()
        status, mensagem = validar_respostas.validar_instituicao(user_instituicao)
        if not status:
            user_instituicao = repetir_input(status, mensagem, 'Instituição', 'instituicao')

        # Input | status de erro | mensagem de erro | Data Conclusão
        user_data_conclusao = input(f'{cores_titulos.cor_branco_inicio}DD/MM/AAAA Conclusão ↬ {cores_titulos.cor_branco_fim}')
        status, mensagem = validar_respostas.validar_data_conclusao(user_data_conclusao)
        if not status:
            user_data_conclusao = repetir_input(status, mensagem, 'DD/MM/AAAA Conclusão', 'data_conclusao')

        # Input | status de erro | mensagem de erro | Carga Horária
        user_carga_horaria = input(f'{cores_titulos.cor_branco_inicio}Carga Horária ↬ {cores_titulos.cor_branco_fim}')
        status, mensagem = validar_respostas.validar_carga_horaria(user_carga_horaria)
        if not status:    
            user_carga_horaria = repetir_input(status, mensagem, 'Carga Horária ↬ ', 'carga_horaria')

        # Input | status de erro | mensagem de erro | Instrutor
        user_instrutor = input(f'{cores_titulos.cor_branco_inicio}Instrutor ↬ {cores_titulos.cor_branco_fim}').title()
        status, mensagem = validar_respostas.validar_instrutor(user_instrutor)
        if not status:
            user_instrutor = repetir_input(status, mensagem, 'Instrutor', 'instrutor')
        
        # Chama e passa a data do usuario para a função que converte pra extenso
        user_data_conclusao = converter_data_extenso(user_data_conclusao)

        # Chama e passa os inputs apos a verificacao para a função que gera os certificados
        gerar_certificado.gerar_certificado(
            user_nome, user_curso, user_instituicao,
            user_data_conclusao, user_carga_horaria, user_instrutor
        )

        for i in range(1, 4):
            os.system('cls' if os.name == 'nt' else 'clear')
            print(f'{cores_titulos.cor_amarelo_inicio}Gerando Certificado{i * '.'}{cores_titulos.cor_amarelo_fim}')
            time.sleep(0.5)
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f'{cores_titulos.cor_verde_inicio}Certificado Gerado com Sucesso!{cores_titulos.cor_verde_fim}')
        time.sleep(1.8)

if __name__ == '__main__':
    main()