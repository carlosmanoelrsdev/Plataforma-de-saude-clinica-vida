import re
import database

#função Registrar usuários classe com formatação
def register_patients_class(name, age, phone):
    new_patient = database.patient_data.patients(name, age, phone)
    database.patients.append(new_patient)

#Função registrar no banco de dados
def register_patient_db(name, age, phone):
    database.patient_data.create_table()
    database.patient_data.insert_patients(name, age, phone)

#função adicionar usuários, com tratamento de erros
def add_patients_admin():
    while True:
        try:
            patients_to_add = int(input('\nQuantos pacientes deseja cadastrar? Digite 0 para finalizar. Máximo 10 por Sessão. '))
            if patients_to_add > 10:
                print('Valor inválido! Tente novamente')
                continue
        except ValueError:
            print('Valor inválido! Tente novamente.')
            continue
        break

    if patients_to_add <= 0:
        print('Finalizando o programa...')
    else:
        for c in range(patients_to_add):
            print(f'Cadastro do {c + 1}º paciente.')
            while True:
                name = str(input('Nome do paciente: ')).strip()
                if name:
                    break
                print('Nome não Pode estar vazio. Tente novamente.')

            while True:
                try:
                    age = int(input('Idade do paciente: ').strip())
                    if age <= 0 or age > 120:
                        print('Idade inválida.')
                    else:
                        break
                except ValueError:
                    print('Idade inválida! Tente novamente.')
                    continue

            while True:
                phone = str(input('Telefone do paciente, Com DDD: ')).strip()
                if not phone:
                    phone = 'Número não cadastrado.'
                    break
                digits = re.sub(r'\D', '', phone)
                if len(digits) == 11:
                    phone = f'({digits[:2]}) {digits[2:7]}-{digits[7:]}'
                    break
                elif len(digits) == 10:
                    phone = f'({digits[:2]}) {digits[2:6]}-{digits[6:]}'
                    break
                else:
                    print('Número inválido.')
            register_patient_db(name, age, phone)
            print('Paciente cadastrado!\n')
