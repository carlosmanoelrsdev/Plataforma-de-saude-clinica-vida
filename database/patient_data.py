import sqlite3
import re

#classe pacientes, não utilizada no momento
class Patients:
    def __init__(self, name, age, phone):
        self.name = name
        self.age = age
        self.phone = phone

#criação de uma tabela sql
def create_table():
    connect  = sqlite3.connect('database/patient_data.db')
    cursor = connect.cursor()

    table = """
            CREATE TABLE IF NOT EXISTS patients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                phone TEXT NOT NULL
                )
    """

    cursor.execute(table)
    connect.commit()
    connect.close()

#função para adicionar usuários
def insert_patients(name, age, phone):
    create_table()
    connect = sqlite3.connect('database/patient_data.db')
    cursor = connect.cursor()
    cursor.execute("""
                   INSERT INTO  patients (name, age, phone)
                   VALUES (?, ?, ?)
                   """, (name, age, phone))
    connect.commit()
    connect.close()

#função para listar usuários
def list_patients():
    connect = sqlite3.connect('database/patient_data.db')
    cursor = connect.cursor()
    cursor.execute("SELECT id, name, age, phone FROM patients")
    results = cursor.fetchall()

    connect.close()

    if not results:
        print('Nenhum paciente cadastrado.')
        return
    print('\n=== Lista de Pacientes ===')
    for patient in results:
        print(f'\033[32mID: \033[0m{patient[0]} '
              f'\033[32mNome: \033[0m{patient[1]} '
              f'\033[32mIdade: \033[0m{patient[2]} '
              f'\033[32mTelefone: \033[0m{patient[3]}')

#função de procurar usuários, com tratamento de erros
def search_patient():
    connect  = sqlite3.connect('database/patient_data.db')
    cursor = connect.cursor()

    while True:
        try:
            search_type = int(input('Qual o tipo de busca:\n 1. NOME \n 2. TELEFONE\n Sua Opção: '))

            if search_type == 1:
                while True:
                    search = str(input('Nome do paciente que deseja buscar: ')).strip().lower()   
                    if not search:
                        print('Por favor, digite o nome do paciente para continuar.')
                        continue
                    break
                cursor.execute("SELECT * FROM patients where name LIKE ?", ('%' + search + '%',))
                break

            elif search_type == 2:
                while True:
                    search = str(input('Número do paciente que deseja buscar: '))
                    if not search:
                        print('Por favor, digite o nome do paciente para continuar.')
                        continue
                    break
                digits = re.sub(r'\D', '', search)
                if len(digits) == 11:
                    search = f'({digits[:2]}) {digits[2:7]}-{digits[7:]}'
                elif len(digits) == 10:
                    search = f'({digits[:2]}) {digits[2:6]}-{digits[6:]}'
                cursor.execute("SELECT * FROM patients where phone LIKE ?", ('%' + search + '%',))
                break

            else:
                print('Opção inválida.')
                    
        except ValueError:
            print('Opção inválida Digite 1. ou 2.')
            continue

    results = cursor.fetchall()
    if not results:
        print("Nenhum paciente foi encontrado.\n")
        return
    
    print('\n=== Informação do Paciente ===')
    for patient in results:
        print(f'\033[32mID: \033[0m{patient[0]} '
              f'\033[32mNome: \033[0m{patient[1]} '
              f'\033[32mIdade: \033[0m{patient[2]} '
              f'\033[32mTelefone: \033[0m{patient[3]}\n')
    