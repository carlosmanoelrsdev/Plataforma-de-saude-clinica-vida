import sqlite3
from database.patient_data import create_table

#Função das estatísticas
def function_statistics():
    create_table()
    connect = sqlite3.connect('database/patient_data.db')
    cursor = connect.cursor()
    cursor.execute("SELECT name, age FROM patients")
    results = cursor.fetchall()
    
    if results:
        #lista das idades
        ages = [age[1] for age in results]
        #paciente mais velho
        max_age = max(results, key=lambda x: x[1])
        #paciente mais novo
        min_age = min(results, key=lambda x: x[1])
        #media dos pacientes
        mean_age = sum(ages) // len(ages)
        #numero total de pacientes
        total_patient = len(ages)
        
        print(f'O paciente mais velho é {max_age[0]} e tem {max_age[1]} anos')
        print(f'O paciente mais novo é {min_age[0]} e tem {min_age[1]} anos.')
        print(f'No total possui {total_patient} pacientes e a média da idade dos pacientes é {mean_age} anos.\n')
