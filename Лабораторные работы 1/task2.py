disc_size_Mb = 1.44
disc_size_b = int(disc_size_Mb * 1024 ** 2)
number_of_pages = 100
strs_on_page = 50
symbol_per_str = 25
weight_symbol = 4
print("Количество книг, помещающихся на дискету:", disc_size_b // (symbol_per_str * strs_on_page * number_of_pages * weight_symbol))
