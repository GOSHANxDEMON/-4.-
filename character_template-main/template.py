from jinja2 import Environment, FileSystemLoader, select_autoescape
import random


def chanses():
    number = random.randint(1,20)
    if number == 1:
        points = random.randint(8,10)
    else:
        points = random.randint(1,7)
    return points

def main():
    clases_base = {
        "Воин":{
            'strength': random.randint(8,10),
            'agility': chanses(),
            'intelligence': chanses(),
            'luck': chanses(),
            'temper': chanses(),
            'image':"./images/warrior.png"
        },
        "Маг":{
            'strength': chanses(),
            'agility': chanses(),
            'intelligence': random.randint(8,10),
            'luck': chanses(),
            'temper': chanses(),
            'image':"./images/wizard.png"
        },
        "Охотник":{
            'strength': chanses(),
            'agility': random.randint(8,10),
            'intelligence': chanses(),
            'luck': chanses(),
            'temper': chanses(),
            'image':"./images/archer.png"
        },
        "Ассасин":{
            'strength': chanses(),
            'agility': chanses(),
            'intelligence': chanses(),
            'luck': random.randint(8,10),
            'temper': chanses(),
            'image':"./images/assasin.png"
        },
        "Бард":{
            'strength': chanses(),
            'agility': chanses(),
            'intelligence': chanses(),
            'luck': chanses(),
            'temper': random.randint(8,10),
            'image':"./images/bard.webp"
        },

    }

    classes = ["Воин","Маг","Охотник","Ассасин","Бард"]
    character_class = int(input("Выберите класс(циферками):Воин,Маг,Охотник,Ассасин,Бард"))
    character_class = classes[character_class-1]
    races = ["Гоблин","Орк","Великан","Человек","Фея"]
    character_race = int(input("Выберите рассу(циферками):Гоблин,Орк,Великан,Человек,Фея"))
    character_race = races[character_race-1]
    number_of_cards = int(input("ВЫберите количество карточек для создания: "))
    skills = {
        "Воин":["Пылающий меч","Тихий убийца","Рывок","Двойной удар","Отражение снарядов"],
        "Маг":["Ледяные шипы","Заморозка","Отравляющее зелье","Огненый шар","Силовой барьер"],
        "Охотник":["Стрелы ветра","Стенающая стрела","Тройной выстрел","Рикошет","Бумеранг"],
        "Ассасин":["Невидимка","Ядовитый кинжал","Бесшумный бег","Убийственная атака","Отвлекающий маневр"],
        "Бард":["Завораживающая песня","Отражение атаки","Охотник","Ассасин","Бард"]
    }
    first_skill,second_skill,third_skill = random.sample(skills[character_class],3)

    env = Environment(
        loader=FileSystemLoader('.'),
        autoescape=select_autoescape(['html'])
    )
    template = env.get_template('template.html')

    # пишем код для получения данных карточки

    rendered_page = template.render(
        name=input("Введите имя персонажа: "),
        character_race = character_race,
        character_class = character_class,
        strength = clases_base[character_class]["strength"],
        agility = clases_base[character_class]["agility"],
        intelligence = clases_base[character_class]["intelligence"],
        luck = clases_base[character_class]["luck"],
        temper = clases_base[character_class]["temper"],
        first_skill = first_skill,
        second_skill = second_skill,
        third_skill = third_skill,
        image = clases_base[character_class]["image"]
    )


    for i in range(1,number_of_cards+1):
        with open(f'./characters/index{i}.html', 'w', encoding="utf8") as file:
            file.write(rendered_page)


if __name__ == '__main__':
    main()
