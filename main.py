import os
import sys
import time
import platform

#безопасный импорт tracemalloc, поэтому оборачиваем в try except
try:
    import tracemalloc
    hav_tracemalloc = True
except ImportError:
    hav_tracemalloc = False

#импорты алгоритмов
import algorithms as algo
from data_generator import generate_test_data

#увеличиваем лимит рекурсии,чтоб не было ошибки
sys.setrecursionlimit(200000)

#определение папки проекта и img внутри нее
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#создаем путь для сохранения графиков
img_dir = os.path.join(BASE_DIR,"img")
if not os.path.exists(img_dir): #если папка не существкет, то создаем ее
    os.makedirs(img_dir)

all_algos = {
    "Bubble": (algo.bubble_sort, "O(n^2)"),
    "Selection": (algo.selection_sort, "O(n^2)"),
    "Insertion": (algo.insertion_sort,"O(n^2)"),
    "Quick": (algo.quick_sort, "O(n log n)"),
    "Merge": (algo.merge_sort, "O(n log n)"),
    "Heap": (algo.heap_sort,"O(n log n)"),
    "Counting": (algo.counting_sort, "O(n)"),
    "Radix": (algo.radix_sort,"O(n)"),
    "Bucket": (algo.bucket_sort, "O(n)"),
    "sorted()": (algo.builtin_sorted, "Builtin"),
    ".sort()": (algo.builtin_sort_method,"Builtin")
}

sizes = [10, 500, 1000, 50000, 1000000] #размеры
data_types = ["Random", "Sorted", "Reversed", "Almost Sorted"] #типы

my_os = platform.system() #определение ОС
#определение интерпретатора
my_python="PyPy" if "PyPy" in sys.version or platform.python_implementation() =="PyPy" else "CPython"

print(f"ЗАПУСК НА ИНТЕРПРЕТАТОРЕ:{my_python}")
#идём по каждому типу данных
for d_type in data_types:
    print(f"ТЕСТИРОВАНИЕ ДЛЯ ТИПА ДАННЫХ: {d_type} [{my_python}]")
    #заголовки
    columns = [f"N={s} (время, мс) | N={s} (память, КБ)" for s in sizes]
    print(f"| ОС | Интерпретатор | Алгоритм | " + " | ".join(columns) + " |")
    print("|" + " | ".join(["---"] * (3+len(sizes) * 2)) + "|")

    time_results = {}#словари для графиков 
    memory_results = {}
#перебираем все алгоритмы
    for name, (sort_func,complexity) in all_algos.items():
        row =[my_os, my_python, name]
        times_line=[] #замеры времени
        mems_line=[] #замеры памяти
        #перебираем размеры N
        for size in sizes:
            #пропускаем медленные алгоритмы
            if complexity=="O(n^2)" and size>=50000:
                row.extend(["-", "-"])
                times_line.append(None)
                mems_line.append(None)
                continue
                
            data_to_sort = generate_test_data(size,d_type) #создаем копию списка элементов определенного размера и типа
            
            #замер времени и памяти
            if hav_tracemalloc:
                tracemalloc.start()
            
            start_time=time.perf_counter() #замер с высокой точностью
            _ =sort_func(data_to_sort)
            end_time=time.perf_counter()
            
            if hav_tracemalloc: #получение наибольшего использования памяти
                _, peak_memory =tracemalloc.get_traced_memory()
                tracemalloc.stop()
                peak_kb =peak_memory/1024 #переводим байты в килобайты
            else:
                peak_kb =0.0  #заглушка, если tracemalloc недоступен в PyPy
            
            elapsed_ms =(end_time-start_time)*1000 #вычисляем время в милсек
            
            row.append(f"{elapsed_ms:.3f}") #создаем данные для консольного вывода
            row.append(f"{peak_kb:.2f}")
            #сохраняем замеры времени и памяти для построения графиков
            times_line.append(elapsed_ms)
            mems_line.append(peak_kb)
        #выводим строку таблицы с резами текущего алгоритма в терминал
        print("| " + " | ".join(row) + " |")
        #привязываем время и память к названию алгоритмов в словарях
        time_results[name] =times_line 
        memory_results[name] =mems_line

    #сохранение графиков в try-except 
    try:
        import matplotlib.pyplot as plt
        file_prefix =f"{d_type.lower().replace(' ','_')}_{my_python.lower()}" #приводим тип и интерпритатор к нижнему регистру и меняем пробелы на _ для названия файлов

        #график времени
        plt.figure(figsize=(11,6))
        for name,times in time_results.items():
            active_sizes = [sizes[idx] for idx in range(len(sizes)) if times[idx] is not None] #фильтруем значения none
            active_times = [t for t in times if t is not None]
            plt.plot(active_sizes,active_times, marker='o', label=name)
        #переводим оси в логарифмический масштаб для больших N
        plt.xscale('log')
        plt.yscale('log')
        #подписываем оси и заголовок
        plt.xlabel('Размер массива (N)')
        plt.ylabel('Время работы (мс)')
        plt.title(f'Время работы ({d_type},{my_python})')
        #делаем сетку и выносим легенду за пределы справа
        plt.grid(True, which="both", linestyle="--")
        plt.legend(bbox_to_anchor=(1.05, 1),loc='upper left')
        plt.savefig(os.path.join(img_dir, f"time_{file_prefix}.png"), bbox_inches='tight') #сохранение графика в папку
        plt.close()

        #график памяти
        plt.figure(figsize=(11, 6))
        for name, mems in memory_results.items():
            active_sizes = [sizes[idx] for idx in range(len(sizes)) if mems[idx] is not None]
            active_mems = [m for m in mems if m is not None]
            plt.plot(active_sizes,active_mems, marker='s', label=name)
        plt.xscale('log')
        plt.yscale('log')
        plt.xlabel('Размер массива (N)')
        plt.ylabel('Пиковая память (КБ)')
        plt.title(f'Потребление памяти ({d_type}, {my_python})')
        plt.grid(True, which="both", linestyle="--")
        plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.savefig(os.path.join(img_dir, f"memory_{file_prefix}.png"), bbox_inches='tight')
        plt.close()
    except Exception as e:
        print(f"графики пропущены для {my_python} ({e})")

    print(f"Тестирование '{d_type}' завершено!")