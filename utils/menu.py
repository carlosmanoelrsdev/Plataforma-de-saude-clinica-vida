from controllers.patients import add_patients_admin
from database.patient_data import list_patients, search_patient, create_table
from controllers.statistics import function_statistics
from os import system, name as os_name

#criação do menu de interação
def menu():
    create_table()
    system('cls' if os_name == 'nt' else 'clear')
    print('Plataforma de Saúde - Clínica vida+')
    print('Bem vindo!'.center(29))

    def register_patients():
        add_patients_admin()
    def show_statistics():
        function_statistics()
    def function_search_patients():
        search_patient()
    def list_all_patients():
        list_patients()
    def close():
        print('Encerrando o Sistema...')

    options = {
        1: register_patients,
        2: show_statistics,
        3: function_search_patients,
        4: list_all_patients,
        5: close
    }
    #opções com tratamento de erro
    def option():
        while True:
            try:
                menu_option = int(input('Escolha sua opção:\n' \
                '1. Cadastrar pacientes\n' \
                '2. Ver estatísticas\n' \
                '3. Buscar pacientes\n' \
                '4. Listar todos pacientes\n' \
                '5. Sair\n' \
                'Sua opção: '))
            except ValueError:
                print('Valor inválido! Digite um número de 1 a 5.\n')
                continue
            function = options.get(menu_option)
            if function:
                function()
                if menu_option == 5:
                    break
            else:
                print('Valor inválido! Digite um número de 1 a 5.\n')
                continue

    option()
