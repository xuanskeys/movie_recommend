import pandas as pd
import numpy as np

# 读取数据
df = pd.read_csv("douban_top250.csv")

movies = df["电影"].tolist()
scores = df["评分"].values

# 相似度函数
def movie_similarity(score1, score2):
    return 1 / (1 + abs(score1 - score2))

# 构建相似度矩阵
similarity_matrix = {}

# 遍历爬取得到的榜单信息（电影名，评分）
for i in range(len(movies)):
    similarity_matrix[movies[i]] = {}

    for j in range(len(movies)):
        if i != j:
            sim = movie_similarity(scores[i], scores[j])
            # 第i个电影跟第j个电影的相似度
            similarity_matrix[movies[i]][movies[j]] = sim

# 推荐函数
def recommend(movie_name, top_n=5):
    # 如果电影名称不在推荐榜单中 返回空
    if movie_name not in similarity_matrix:
        return []

    similar_movies = sorted(
        similarity_matrix[movie_name].items(),
        # 按“相似度”排序
        key=lambda x: x[1],
        # 从大到小排序（高相似度 → 低相似度）
        reverse=True
    )
    # lambda x: x[1] 是啥？
    # 每个元素：("阿甘正传", 0.98)
    # x[0] = 电影名
    # x[1] = 相似度
    # x: x[1] 按照相似度排序

    # 取前top_n个结果 且取电影名
    return [m[0] for m in similar_movies[:top_n]]