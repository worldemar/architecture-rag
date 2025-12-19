from sklearn.feature_extraction.text import TfidfVectorizer

# 1️⃣ Корпус: даже одна строка должна быть в списке
corpus = ["кофе кофе с молоком и сахаром", "чай с молоком"]

# 2️⃣ Создаём векторизатор и обучаем его на корпусе
vectorizer = TfidfVectorizer()          # можно задать токенайзер, стоп-слова, n-граммы и т. д.
X = vectorizer.fit_transform(corpus)    # ← результат — scipy.sparse.csr_matrix

# 3️⃣ Смотрим, что получилось
print(type(X), X.shape)                 # <class 'scipy.sparse.csr.csr_matrix'> (2, 4)
print(vectorizer.get_feature_names_out())  # ['кофе' 'молоком' 'сахаром' 'чай']
print(X)                                # сам разрежённый вектор
