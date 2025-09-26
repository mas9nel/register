from datetime import date

# зарезервированные имена
reserved = ["admin", "root", "system"]

# латинский алфавит
alphabit = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

# специальные символы
spec_simbols = "\\|/><,?[]}{()#№!$;:%*~`"

# Кастомное исключение для ошибок валидации
class ValidationError(Exception):
    pass

# получаем ник
def username() -> str :
        
    print(
            "\033[1m**Введите ваш никнейм соблюдая следующие требования:**\033[0m\n"
            "— Длина никнейма от 3 до 20 символов;\n" 
            "— Первый символ никнейма — буква латиницы или подчёркивание (_);\n"
            "— Остальные символы — только латинские буквы, цифры или подчёркивание;\n"
            "— Никнейм без пробелов и других спецсимволов;\n̶"
            f"— Никнейм не входит в список зарезервированных: {reserved}."
        )

    while True:
            
        try:
           
            username = input()

            if (len(username) < 3):
                raise ValidationError("Имя слишком короткое")
                
            if (len(username) > 20):
                raise ValidationError("Имя слишком длинное")
                
            if not(username[0] == "_" or username[0].isalpha()):
                raise ValidationError("Первый символ должен быть либо латинской буквой, либо подчеркиванием")
                    
            if not all(char in f"{alphabit}_1234567890" for char in username):
                raise ValidationError("Имя должно содержать только латинские буквы, цифры или подчеркивания")
                
            if any(char in f"{spec_simbols}@ " for char in username):
                raise ValidationError("Нельзя применять специальные символы или пробел")

            if any(username == word for word in reserved):
                raise ValidationError(f"Нельзя применять зарезервированные имена: {reserved}")
                
            return username
                
        except ValidationError as e:
            print(f"Ошибка: {e}!")


# получаем email 
def email() -> str :

    print(
            "\033[1m**Введите ваш email соблюдая следующие требования:**\033[0m\n"
            "̶  В email нет пробельных символов;\n"
            "̶  В email ровно одна @;\n"
            "̶  До @ есть непустая локальная часть, после @ — непустой домен;\n"
            "̶  В домене есть точка, не в начале/конце домена и не две подряд;\n"
            "̶  Общая длина ≤ 254 символов;\n"
            f"̶  В email отсутствуют символы: \"{spec_simbols}\"."
        )
    while True:

        try:

            email = input()

            if any(char.isspace() for char in email):
                raise ValidationError("Пробелов быть недолжно")
            
            if (email.count("@") != 1):
                raise ValidationError("Должен быть один символ @")
            
            if (len(email) > 254):
                raise ValidationError("Слишком много символов")
            
            if any(char in f"{spec_simbols}" for char in email):
                raise ValidationError(f"Email не может содержать специальные символы: {spec_simbols}")

            if not all(word for word in email.split("@")):
                raise ValidationError("Адресс составлен некоректно (отсутствует локальная часть или домен)")

            domain = email.split("@")[1]

            if any(not simbols for simbols in domain.split(".")):
                raise ValidationError("Неверно заполнен домен")

            return email

        except ValidationError as e:
            print(f"Ошибка: {e}!")


# получаем телефон
def phone() -> str :

    print(
            "\033[1m**Введите ваш номер телефона соблюдая следующие требования:**\033[0m\n"
            "— Телефон начинается с '+';\n"
            "— После + в номере — только цифры;\n"
            "— Количество цифр в номере 10–14;\n"
            "̶  Номер не начинается с +0;\n"
            "̶  Не все цифры в номере одинаковые."
        )
    while True:

        try:

            phone = input()

            if (phone[0] != "+"):
                raise ValidationError("Номер должен начинаться с '+'")

            if not all(number.isdigit() for number in phone[1:]):
                raise ValidationError("В номере должны быть только цифры")
            
            if not (9 < len(phone[1:]) < 15):
                raise ValidationError("Некорректное колличество цифр")

            if (phone[1] == "0"):
                raise ValidationError("Номер не должен начинаться с +0")

            if (len(set(char for char in phone[1:])) == 1):
                raise ValidationError("Цифры в номере должны отличаться")

            return phone

        except ValidationError as e:
            print(f"Ошибка: {e}!")

# получаем пароль
def password(username : str, email : str) -> str:

    print(
            "\033[1m**Введите ваш пароль соблюдая следующие требования:**\033[0m\n"
            "̶  В пароле обязана быть строчная буква;\n"
            "̶  В пароле обязана быть заглавная буква;\n"
            "̶  В пароле обязана быть цифра;\n"
            "̶  В пароле обязан быть спецсимвол из набора: \"!@#$%^&*()-_=+[]}{;:,.?\";\n"
            "̶  В пароле нет пробельных символов;\n"
            "̶  Пароль не должен совпадать с ником или почтой."
        )

    while True:
        try:

            password = input()

            if not any(char.islower() for char in password):
                raise ValidationError("В папроле обязана быть строчная буква")
        
            if not any(char.isupper() for char in password):
                raise ValidationError("В папроле обязана быть заглавная буква")
            
            if not any(char.isdigit() for char in password):
                raise ValidationError("В папроле обязана быть цифра")
            
            if not any(char in f"{spec_simbols}@." for char in password):
                raise ValidationError(f"В папроле обязан быть один из специальных символов: \"{spec_simbols}@.\"")

            if any(char.isspace() for char in password):
                raise ValidationError("В пароле не должно быть пробелов")
            
            if (username.lower() == password.lower() or email.lower() == password.lower()):
                raise ValidationError("Ник или почта это сомнительный вариант для пароля")

            return password

        except ValidationError as e:
            print(f"Ошибка: {e}!")

# проверка по алгоритму луна
def luhn_check(card : str) -> bool:
    
    total_sum = 0
    
    for i, num in enumerate(reversed(card)): 
        num = int(num)

        if (i % 2 == 1):
            num *= 2
            
            if num > 9:
                num -= 9
    
        total_sum += num
    
    return total_sum % 10 == 0

# берем данные о карте
def payment() -> dict:

    payment = {
        "card" : str,
        "card_expiry": date
    }
    
    print(
            "\033[1m**Введите номер вашей банковской карты соблюдая следующие требования:**\033[0m\n"
            "̶  Длина номера должна быть от 12 до 19 символов;\n"
            "̶  В номере должны быть использованы только числа."
        )
    
    while True:
        try:
            
            card = input().replace(" ", "")

            if not (11 < len(card) < 20):
                raise ValidationError("Длина номера должна быть от 12 до 19 символов")

            if not any(num.isdigit() for num in card):
                raise ValidationError("В номере должны быть использованы только числа")
            
            if not (luhn_check(card)):
                raise ValidationError("Некоректный номер")
            
            payment["card"] = card

            break

        except ValidationError as e:
            print(f"Ошибка: {e}!")
        
    print(
            "\033[1m**Введите срок действия вашей банковской карты соблюдая следующие требования:**\033[0m\n"
            "̶  Формат ввода: ММ/YY или MM/YYYY;\n"
            "̶  Месяц вводится в формате 01, 02, ..., 11, 12."
        )
    
    while True:
        try:

            card_expiry = input()

            if (card_expiry.count("/") != 1):
                raise ValidationError("Необходим ровно один знак \"/\"")
            
            if not (len(card_expiry) == 5 or len(card_expiry) == 7):
                raise ValidationError("Не верное колличество символов")

            if not any(num.isdigit() for num in card_expiry.split("/")):
                raise ValidationError("В дате обязаны быть только числа")

            month, year = card_expiry.split("/")

            if not (0 < int(month) < 13):
                raise ValidationError("Месяц не может быть меньше 1 и больше 12")
            
            if (0 > int(year)):
                raise ValidationError("Год не может быть меньше 0")
            
            if (len(year) == 2):
                year = int(year) + 2000

            payment["card_expiry"] = date(int(year), int(month), 1)

            break

        except ValidationError as e:
            print(f"Ошибка: {e}!")

    return payment