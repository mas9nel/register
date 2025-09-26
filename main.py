import exelqueries

# Кастомное исключение для ошибок валидации
class ValidationError(Exception):
    pass

print("\033[1m**Здраствуйте! Вас преветствует программа по сбору данных.**\033[0m")

while True:
    
    try:

        print(
                "\033[1m**Выберите действие, введя число указанное перед необходимым вариантом:**\033[0m\n"
                "1 Добавить новую учетную запись.\n"
                "2 Вывести список пользователей.\n"
                "3 Выгрузить данные пользователя по UUID в формате *.docx.\n"
                "4 Выгрузить данные пользователя по UUID в формате *.json."
            )
        
        choice = input()

        if choice not in ["1", "2", "3", "4"]:
            raise ValidationError("Вы выбрали некорректное значение!")
        
        if (choice == "1"): 
            exelqueries.add_user_to_excel()

        if (choice == "2"):
            while True:
                try:
                    
                    exelqueries.print_users()
                    
                    print(
                            "\033[1m**Выберите действие, введя число указанное перед необходимым вариантом:**\033[0m\n"
                            "1 Удалить выбранного пользователя.\n"
                            "2 Закрыть меню."
                        )
                    
                    choice = input()   

                    if choice not in ["1", "2"]:
                        raise ValidationError("Вы выбрали некорректное значение!")
                    
                    if (choice == "1"): 
                        
                        choice = input("Введите ID пользователя которого вы хотите удалить:\n")
                        
                        try:
                            
                            if not exelqueries.delete_user_by_uuid(choice):
                                raise ValidationError("Пользователя с данным ID несуществует!")
                            
                            exelqueries.delete_user_by_uuid(choice)
                            break

                        except ValidationError as e:
                            
                            print(f"Ошибка: {e}!")

                    if (choice == "2"):
                        break

                except ValidationError as e:
                    print(f"Ошибка: {e}!")
        
        if (choice == "3"):

            exelqueries.print_users()
            choice = input("Введите ID пользователя которого вы хотите выгрузить в формате *.docx:\n")
            exelqueries.create_user_document(choice)

        if (choice == "4"):

            exelqueries.print_users()
            choice = input("Введите ID пользователя которого вы хотите выгрузить в формате *.json:\n")
            exelqueries.export_user_json(choice)


    except ValidationError as e:
            print(f"Ошибка: {e}!")