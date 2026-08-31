import random

def generate_test_data(size, data_type="Random"):
    random.seed(42) #фиксируем seed, чтобы данные были одинаковыми при каждом запуске
    
    if data_type =="Random": #рандомные числа
        return [random.randint(-50000, 50000) for _ in range(size)] #список элементов от -50000 и до 50000
        
    elif data_type =="Sorted": #полностью отсортированные 
        return list(range(size))
        
    elif data_type =="Reversed": #обратно отсортированные
        return list(range(size,0,-1))
        
    elif data_type =="Almost Sorted":
        a =list(range(size)) #создаём обычный отсортированный список
        #5% элементов случайно меняем местами
        chang_count = int(size*0.05)//2
        if chang_count==0 and size>1: #если мало чисел, то хотя б один обмен
            chang_count =1
        for _ in range(chang_count): #деалем случайные перестановки
            idx1=random.randint(0, size - 1)
            idx2=random.randint(0, size - 1)
            a[idx1],a[idx2]=a[idx2],a[idx1] #меняем местами
        return a