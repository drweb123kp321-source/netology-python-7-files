import os


def read_cook_book(file_path: str) -> dict:
    cook_book = {}
    with open(file_path, 'r', encoding='utf-8') as f:
        while True:
            dish_name = f.readline()
            if not dish_name:
                break
            dish_name = dish_name.strip()
            if not dish_name:
                continue

            ingredients_count_line = f.readline().strip()
            ingredients_count = int(ingredients_count_line)

            ingredients = []
            for _ in range(ingredients_count):
                line = f.readline().strip()
                if not line:
                    continue
                name, quantity, measure = line.split(' | ')
                ingredients.append({
                    'ingredient_name': name,
                    'quantity': int(quantity),
                    'measure': measure,
                })

            cook_book[dish_name] = ingredients
            f.readline()

    return cook_book


def get_shop_list_by_dishes(dishes: list, person_count: int, cook_book: dict) -> dict:
    shop_list = {}

    for dish in dishes:
        if dish not in cook_book:
            raise KeyError(f'Блюдо \"{dish}\" отсутствует в cook_book')

        for ingredient in cook_book[dish]:
            name = ingredient['ingredient_name']
            measure = ingredient['measure']
            quantity = ingredient['quantity'] * person_count

            if name in shop_list:
                shop_list[name]['quantity'] += quantity
            else:
                shop_list[name] = {
                    'measure': measure,
                    'quantity': quantity,
                }

    return shop_list


def merge_files(input_dir: str, output_file: str) -> None:
    files_info = []

    for filename in os.listdir(input_dir):
        filepath = os.path.join(input_dir, filename)
        if not os.path.isfile(filepath):
            continue
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        files_info.append({
            'name': filename,
            'line_count': len(lines),
            'lines': lines,
        })

    files_info.sort(key=lambda item: item['line_count'])

    with open(output_file, 'w', encoding='utf-8') as out:
        for info in files_info:
            out.write(info['name'] + '\n')
            out.write(str(info['line_count']) + '\n')
            out.writelines(info['lines'])
            out.write('\n')


def main():
    recipes_path = os.path.join('data', 'recipes.txt')
    cook_book = read_cook_book(recipes_path)
    print('Cook book:')
    for dish, ingredients in cook_book.items():
        print(dish, ':', ingredients)
    print()

    dishes = ['Запеченный картофель', 'Омлет']
    person_count = 2
    shop_list = get_shop_list_by_dishes(dishes, person_count, cook_book)
    print('Shop list for', dishes, 'x', person_count, 'person(s):')
    for name, data in shop_list.items():
        print(f'{name}: {data[\"quantity\"]} {data[\"measure\"]}')
    print()

    input_dir = os.path.join('data', 'sorted')
    output_path = os.path.join('data', 'result.txt')
    merge_files(input_dir, output_path)
    print(f'Merged file saved to: {output_path}')


if __name__ == '__main__':
    main()