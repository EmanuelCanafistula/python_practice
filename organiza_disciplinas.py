alunos = [
    {"student_id": "S1", "grades": [85, 86, 87], "subjects": ["Math", "Math", "Math"]},
    {"student_id": "S2", "grades": [95, 96, 97], "subjects": ["Math", "Math", "Math"]}]

def transform_dataset(data):
    # Sua solução aqui
    students_ids = [id.get("student_id") for id in data if all(grade > 70 for grade in id["grades"])]
    disciplinas = [set(sub.get("subjects")) for sub in data if all(grade > 70 for grade in sub["grades"])]
    
    if students_ids != []:
        # Etapa 1: Calcule a média das notas de cada estudante e filtre os estudantes qualificados
        # (estudantes com todas as notas acima de 70)
        media = [round(sum(nota.get("grades"))/len(nota["grades"]), 2) for nota in data if all(grade > 70 for grade in nota["grades"])]
        media_ids = set()
        for i, student in enumerate(students_ids):
            if media_ids == set():
                media_ids = {
                    student: media[i]
                }
            else:
                media_ids[student] = media[i]
        # Etapa 2: Crie um resumo das disciplinas cursadas pelos estudantes qualificados
        lista_unica = [item for sub in disciplinas for item in sub]
        contador_disciplinas = [lista_unica.count(item) for item in lista_unica]
        resumo_disciplinas = set()
        for i, dis in enumerate(lista_unica):
            if resumo_disciplinas == set():
                resumo_disciplinas = {
                    dis: contador_disciplinas[i]
                }
            else:
                resumo_disciplinas[dis] = contador_disciplinas[i]

        # Etapa 3: Retorne o dicionário final com qualified_students e subject_summary
        result = {
            'qualified_students': media_ids,
            'subject_summary': resumo_disciplinas
        }
    
    else:
        result = {
            'qualified_students': {},
            'subject_summary': {}
        }

    return result

print(transform_dataset(alunos))
