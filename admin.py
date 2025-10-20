def solve(models: list, available: list, manufacturers: list):
    repair_count = 0 # количество дисков, которые купит сисадмин
    ssds = [] # модели дисков из списка models, которые купит сисадмин
    # код вашего решения ниже:
    j=0
    for model in models:
        i=0
        if available[j]>0:
            j+=1
            while i<len(manufacturers):
                if model.find(manufacturers[i])>0:
                    ssds.append(model)
                    repair_count+=1
                    break
                else:i+=1
        else:j+=1
    return ssds, repair_count # Этот код менять не нужно


models = ['480 ГБ 2.5" SATA накопитель Kingston A400', '500 ГБ 2.5" SATA накопитель Samsung 870 EVO',
            '480 ГБ 2.5" SATA накопитель ADATA SU650', '240 ГБ 2.5" SATA накопитель ADATA SU650',
            '250 ГБ 2.5" SATA накопитель Samsung 870 EVO', '256 ГБ 2.5" SATA накопитель Apacer AS350 PANTHER',
            '480 ГБ 2.5" SATA накопитель WD Green', '500 ГБ 2.5" SATA накопитель WD Red SA500']
available = [1, 1, 1, 1, 0, 1, 1, 0]
manufacturers = ['Intel', 'Samsung', 'WD']

result = solve(models, available, manufacturers)
assert result == (['500 ГБ 2.5" SATA накопитель Samsung 870 EVO', '480 ГБ 2.5" SATA накопитель WD Green'], 2), \
        f"Неверный результат: {result}"
