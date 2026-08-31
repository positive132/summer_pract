#O(n^2)
def bubble_sort(a):
    n = len(a)
    for i in range(n):
        for j in range(0, n-i- 1): #сравниваем соседние пары
            if a[j]>a[j+1]: #если текущий элемент больше, то меняем их местами
                a[j],a[j+1] =a[j+1],a[j]
    return a

def selection_sort(a):
    n =len(a)
    for i in range(n):
        min_idx =i #предпологаем, что текущий элемент минимальный
        for j in range(i+1,n): #ищем наименьший в оставшейся части
            if a[j]<a[min_idx]:
                min_idx =j #запоминаем индекс
        a[i],a[min_idx] =a[min_idx],a[i] #меняем найденный минимальный с текущим
    return a

def insertion_sort(a):
    for i in range(1,len(a)):
        now =a[i] #элемент для вставки
        j =i-1
        while j>=0 and now<a[j]: #сдвигаем элементы которые больше now вправо на один
            a[j+1] =a[j]
            j-=1
        a[j+1] =now #вставляем наш элемент на свободное место 
    return a


#O(n log n) 
def quick_sort(arr):
    # Быстрая сортировка "на месте" (In-place) для экономии памяти и защиты от RecursionError
   def quick_sort(arr):
    # Быстрая сортировка O(n log n): делит массив пополам относительно опорного элемента
    def _quick_sort(items, low, high):
        if low < high:
            pivot = items[(low + high) // 2]
            i, j = low, high
            while i <= j:
                while items[i] < pivot: i += 1
                while items[j] > pivot: j -= 1
                if i <= j:
                    items[i], items[j] = items[j], items[i] # Меняем местами нарушителей порядка
                    i += 1
                    j -= 1
            _quick_sort(items, low, j)   # Сортируем левую часть
            _quick_sort(items, i, high)  # Сортируем правую часть
    res = list(arr)
    _quick_sort(res, 0, len(res) - 1)
    return res

def merge_sort(arr):
    # Сортировка слиянием O(n log n): рекурсивно делит массив и сливает в правильном порядке
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])   # Сортируем левую половину
    right = merge_sort(arr[mid:])  # Сортируем правую половину
    result = []
    i = j = 0
    while i < len(left) and j < len(right): # Сливаем элементы, сравнивая их друг с другом
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])   # Добираем остатки левой половины
    result.extend(right[j:])  # Добираем остатки правой половины
    return result

def heap_sort(arr):
    # Пирамидальная сортировка O(n log n): строит дерево-кучу и забирает оттуда максимумы
    def heapify(nums, n, i): # Поддерживает свойство кучи (родитель больше детей)
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n and nums[i] < nums[left]: largest = left
        if right < n and nums[largest] < nums[right]: largest = right
        if largest != i:
            nums[i], nums[largest] = nums[largest], nums[i]
            heapify(nums, n, largest)
    n = len(arr)
    res = list(arr)
    for i in range(n // 2 - 1, -1, -1): # Шаг 1: Превращаем массив в max-heapкучу
        heapify(res, n, i)
    for i in range(n - 1, 0, -1): # Шаг 2: Поочередно выносим максимум в конец массива
        res[0], res[i] = res[i], res[0]
        heapify(res, i, 0)
    return res

def counting_sort(arr):
    # Сортировка подсчетом O(n + k): считает количество вхождений каждого числа
    if not arr:
        return arr
    min_val, max_val = min(arr), max(arr)
    val_range = max_val - min_val + 1
    count = [0] * val_range # Массив для хранения частоты чисел
    output = [0] * len(arr) # Результирующий массив
    for num in arr:
        count[num - min_val] += 1
    for i in range(1, len(count)): # Вычисляем конечные индексы для стабильной вставки
        count[i] += count[i - 1]
    for num in reversed(arr): # Расставляем элементы по местам с конца
        output[count[num - min_val] - 1] = num
        count[num - min_val] -= 1
    return output

def radix_sort(arr):
    # Поразрядная сортировка O(nk): сортирует числа последовательно (единицы, десятки, сотни...)
    if not arr:
        return arr
    shift = min(arr)
    if shift < 0: arr = [x - shift for x in arr] # Избавляемся от отрицательных чисел временным сдвигом
    else: shift = 0
    max_val = max(arr)
    exp = 1
    while max_val // exp > 0: # Проходим по всем разрядам чисел
        output = [0] * len(arr)
        count = [0] * 10
        for i in range(len(arr)):
            index = (arr[i] // exp) % 10
            count[index] += 1
        for i in range(1, 10):
            count[i] += count[i - 1]
        for i in range(len(arr) - 1, -1, -1):
            index = (arr[i] // exp) % 10
            output[count[index] - 1] = arr[i]
            count[index] -= 1
        arr = list(output)
        exp *= 10
    if shift < 0: arr = [x + shift for x in arr] # Возвращаем исходные значения (откатываем сдвиг)
    return arr

def insertion_sort(bucket):
    # Вспомогательная сортировка вставками для блоков в bucket_sort
    for i in range(1, len(bucket)):
        key = bucket[i]
        j = i - 1
        while j >= 0 and bucket[j] > key:
            bucket[j + 1] = bucket[j]
            j -= 1
        bucket[j + 1] = key
    return bucket

def bucket_sort(arr):
    # Блочная сортировка: раскидывает элементы по "корзинам", затем сортирует каждую отдельно
    if not arr:
        return arr
    min_val, max_val = min(arr), max(arr)
    if min_val == max_val:
        return arr
    buckets_count = max(10, len(arr) // 15)
    buckets = [[] for _ in range(buckets_count)]
    for num in arr: # Распределяем элементы по подходящим индексам корзин
        idx = int((num - min_val) / (max_val - min_val) * (buckets_count - 1))
        buckets[idx].append(num)
    result = []
    for bucket in buckets: # Сортируем каждую корзину вставками и склеиваем в один массив
        result.extend(insertion_sort(bucket))
    return result

def builtin_sorted(arr):
    # Timsort (O(n log n)): Встроенная функция Python, создает новый отсортированный список
    return sorted(arr)

def builtin_sort_method(arr):
    # Timsort (O(n log n)): Встроенный метод .sort(), меняет копию массива "на месте"
    copy_arr = list(arr)
    copy_arr.sort()
    return copy_arr
