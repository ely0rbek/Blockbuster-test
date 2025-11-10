import pandas as pd
# a=[1,7,2]
# myvar=pd.Series(a,index=['isabel','y','z'])
# calories={"day1":'Dushanba',"day2":'Seshanba',"day3":'chorshanba'}
# new_var=pd.Series(calories,index=['day1','day2'])
# # print(new_var)

# data={
#     "calories":[420,380,390],
#     "duration":[50,40,45]
# }

# my_var_two=pd.DataFrame(data,index=['x','y','z'])
# print(my_var_two)

# df=pd.read_csv("data.csv")
# print(df.head())        # datasetni boshidagi 5 ta element
# print(df.tail(10))      # oxiridan 10 ta elementni korsatadi
# print(df.shape)           # return numbers of rows and columns
# print(df.info())          # info about rows and columns
# print(df.describe())        # return statistic infos

# print(df['Duration'])       # Duration ustini qaytarish
# print(df[["Duration","Pulse"]])     # bir nechta ustunlarni korsatish
# print(df.loc[0])                # 0 chi qator
# print(df.loc[0,"Duration"])         # 0 chi qator va Duration dagi kesishma qiymat
# print(df.iloc[2:5,1:3])             #rows between 2 and 5. columns between 1:3
# print(df[df["Duration"]>45])            # Durationdagi qiymatlarining 45 dan yuqori
# print(df[(df["Duration"]>30) & (df["Pulse"]>110)])


# df["Square_Duration"]=df["Duration"]*2
# print(df["Square_Duration"])

# df.dropna()                 # null qiymatlarni ochirish 
# print(df.dropna(inplace=True))
# df.fillna(0)                  # null qiymatlarni 0 bilan toldirish
# df.fillna({"Duration":130}, inplace=True)           # faqat Duration ustundagi null qiymatlarga 130 yoziladi va df ni ozi ozgaradi(yangi df qaytarmaydi)

# df.rename(columns={"old":"new"})        # ustun nomini o'zgartirish
# df.drop(columns = ["temp"])             # ortiqcha ustunni ochirish


# print(df["Duration"].mean())            # Duration ustuning o'rtacha qiymati

# print(df["Duration"].median())              # sortlab ortadagi qiymatni qaytaradi
# print(df["Pulse"].mode())                       # seria da eng kop takrorlanganini qaytaradi
# print(df.to_datetime(df["Date"], format='mixed'))           # Date ustundagi barcha type dagi date larni bir xil datetime typega o'tqazadi
# print(df.duplicated())                          # har bir row uchun True or False qaytaradi agar takrorlangan bo'lsa.
# print(df.drop_duplicates())                         # dublikatlarni ochirish
# print(df.isnull().sum())

# print(df.groupby("Duration")["Pulse"].mean())       # Duration qiymatlari boyicha Pulse larini ortacha
# print(df["Pulse"].sum())                # Pulse lar o'rtachasi
# print(df["Pulse"].max())                    # Pulse max qiymati
# print(df.value_counts("Pulse"))             # Har bir Pulse necha marta takrorlangan


# print(df.sort_values(by="Duration",ascending=False))        # Duration boyicha kamayish tartibda
# df=pd.read_json("data.json")
# print(df.to_string())


# print(pd.options.display.max_rows)




# ----------------------------- Movies CSV -------------------------------
movies_df=pd.read_csv("movies.csv")
# def rate_category(rating):
#     if rating>=8.0:
#         return 'Excellent'
#     elif rating>=7.0:
#         return 'Good'
#     else:
#         return'Average'

# movies_df['rating_category']=movies_df['rating'].apply(rate_category)
# print(movies_df[['title','rating','rating_category']].head(4))

# genre_revenue=movies_df.groupby('genre')['revenue_millions'].mean()
# sorted_genre_revenue=genre_revenue.sort_values(ascending=False)
# print(sorted_genre_revenue)

# high_rated_directors=movies_df.groupby('director').agg(
#     movie_count=('title','count'),
#     avg_rating=('rating','mean'),
#     avg_revenue=('revenue_millions','mean')
# ).sort_values(by='avg_rating',ascending=False)
# print(high_rated_directors)






# -------------------------------------Visualization with Matplotlib ---------------------------
# import matplotlib.pyplot as plt

# yearly_avg_rating=movies_df.groupby('year')['rating'].mean()

# yearly_avg_rating.plot(
#     kind='bar',
#     title="Average Movie Rating by Year",
#     xlabel="year",
#     ylabel="Average rating"
# )

# plt.tight_layout()
# plt.show()

import numpy as np
my_list=[1,2,3,4,5]
my_array=np.array(my_list)

# print(f"1D array: {my_array}")
# print(f"Type: {type(my_array)}")

zeros=np.zeros((3,3))
# print(f"\nZeros:\n{zeros}")

sequence=np.arange(0,10)
# print(f"\nSequence (arange): {sequence}")

evenly_spaced=np.linspace(0,1,5)
# print(f"\nEvenly spaced (linspace): {evenly_spaced}")

data = np.array([[1, 2, 3, 4],
                [5, 6, 7, 8],
                [9, 10, 11, 12]])

element=data[1,2]
# print(element)
row1=data[1,:]
# print(f"Row 1 is {row1}")

column1=data[:,1]
# print(f"column 1 is {column1}")

sub_matrix=data[:2,:2]
# print(f"\nSub-matrix:\n{sub_matrix}")

a=np.arange(12)
# print(a)

b=a.reshape(3,4)
# print(b)


flat_copy=b.flatten()               # arrayni 1D korinishga olib keladi va copy of array bilan ishlidi
# print(flat_copy)



ravel_view=b.ravel()                # bu ham arrayni 1D ga keltiradi va korsatkich bilan ishlidi(yani ravel_view ozgarsa b ham ozgaradi)           
# print(ravel_view)


# print(f"Original matrix b (3x4):\n{b}")
transposed=b.T                                              # b matritsani transpose qilib berdi
# print(f"\nTransposed matrix (4x3):\n{transposed}")


mat_A = np.array([[1, 2], [3, 4]])
mat_B = np.array([[5, 6], [7, 8]])

element_wise_prod=mat_A*mat_B                   # wise product - a matritsani mos elementini b matritsani mos elementiga kopaytirish
# print(element_wise_prod)



matrix_prod=mat_A@mat_B                         # matritsani matritsaga kopaytirish
# print(f"\nMatrix product (using @):\n{matrix_prod}")


matrix_prod_dot=np.dot(mat_A,mat_B)             # bu ham @ ga oxshash lek yaxshiroq
# print(f"\nMatrix product (using np.dot):\n{matrix_prod_dot}")

# import random
# random.seed(42)

# print(f"Random float: {random.random()}")

# print(f"Random integer: {random.randint(1,10)}")

from numpy.random import default_rng

rng=default_rng(seed=42)


uniform_array=rng.random((3,4))
# print(uniform_array)


normal_array=rng.standard_normal((3,4))
# print(normal_array)

int_array=rng.integers(low=0,high=100,size=20)
# print(int_array)


#arr = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

# for x in np.nditer(arr):
#     print(x)



# arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])

# for idx,x in np.ndenumerate(arr):
#     print(f"{idx} index qiymati - {x}")



# arr1 = np.array([[1, 2], [3, 4]])

# arr2 = np.array([[5, 6], [7, 8]])

# arr=np.concatenate((arr1,arr2),axis=1)
# print(arr)



# arr = np.array([1, 2, 3, 4, 5])
# newarr=np.array_split(arr,2)                    # arr ni 2 qismga ajratadi
# print(newarr)


# arr = np.array([1, 2, 3, 4, 5, 4, 4])
# x=np.where(arr%2==0)                                # where index qaytaradi
# print(x)



# arr = np.array([6, 7, 8, 9, 7])
# y=np.searchsorted(arr,7,side='right')                             
# print(y)


arr = np.array([6, -7, 18, 9, 7])
print(np.sort(arr))