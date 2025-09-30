lst = [1, 2, 3, 4, 5]
print("Обратный список:", lst[::-1])

def list_sort(lst):
    return sorted(lst, key=abs, reverse=True)

print("Сортировка:", list_sort([3, -7, 2, -10, 5]))

def change(lst):
    lst[0], lst[-1] = lst[-1], lst[0]
    return lst

print("Замена:", change([10, 20, 30, 40]))