
import cores_titulos

# Verifica se o campo nome não esta vazio
def validar_nome(nome):
    if not nome.strip():
        return False, f'{cores_titulos.cor_vermelho_inicio}Campo [NOME] em branco!{cores_titulos.cor_vermelho_fim}'
    return True, ''

# Verifica se o campo curso não esta vazio
def validar_curso(curso):
    if not curso.strip():
        return False, f'{cores_titulos.cor_vermelho_inicio}Campo [CURSO] em branco!{cores_titulos.cor_vermelho_fim}'
    return True, ''

# Verifica se o campo instituicao não esta vazio
def validar_instituicao(instituicao):
    if not instituicao.strip():
        return False, f'{cores_titulos.cor_vermelho_inicio}Campo [INSTITUIÇÃO] em branco!{cores_titulos.cor_vermelho_fim}'
    return True, ''

# Verifica se a data não esta vazio, se todos os caracteres da data são digitos,
# verifica quantos digitos tem a data sem contar com os / e verifica se tem / em DD/MM/AAAA
def validar_data_conclusao(data):
    if not data.strip():
        return False, f'{cores_titulos.cor_vermelho_inicio}Campo [DATA] em branco!{cores_titulos.cor_vermelho_fim}'
    
    apenas_digitos_data = data.split('/')
    for num in apenas_digitos_data:
        if not num.isdigit():
            return False, f'{cores_titulos.cor_vermelho_inicio}[DATA] inválida!{cores_titulos.cor_vermelho_fim}'

    digitos_juntos_data = ''.join(num for num in apenas_digitos_data)
    if len(digitos_juntos_data) > 8:
        return False, f'{cores_titulos.cor_vermelho_inicio}[DATA] inválida!{cores_titulos.cor_vermelho_fim}'
    
    if not data[2] == '/' and not data[5] == '/':
        return False, f'{cores_titulos.cor_vermelho_inicio}[DATA] inválida!{cores_titulos.cor_vermelho_fim}'

    return True, ''

# Verifica se o campo carga horaria esta vazio
def validar_carga_horaria(carga_horaria):
    if not carga_horaria.strip():
        return False, f'{cores_titulos.cor_vermelho_inicio}Campo [CARGA HORÁRIA] em branco!{cores_titulos.cor_vermelho_fim}'
    return True, ''

# Verifica se o campo instrutor esta vazio
def validar_instrutor(instrutor):
    if not instrutor.strip():
        return False, f'{cores_titulos.cor_vermelho_inicio}Campo [INSTRUTOR] em branco!{cores_titulos.cor_vermelho_fim}'
    return True, ''
        