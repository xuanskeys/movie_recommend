import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
import time
import numpy as np

# ========================
# 1️⃣ 请求函数
# ========================
def fetch_page(url):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # 检查请求是否成功
        return response.text
    except Exception as e:
        print("请求失败：", e)
        return None


# ========================
# 2️⃣ 解析函数
# ========================
def parse_html(html):
    soup = BeautifulSoup(html, "html.parser")
    items = soup.find_all("div", class_="item")
    movies = []

    for item in items:
        try:
            title = item.find("span", class_="title").text
            rating = float(item.find("span", class_="rating_num").text)

            movies.append({
                "电影": title,
                "评分": rating
            })
        except:
            continue

    return movies


# ========================
# 3️⃣ 爬取所有页面
# ========================
def crawl_douban():
    all_movies = []

    for start in range(0, 250, 25):
        url = f"https://movie.douban.com/top250?start={start}"
        print(f"正在爬取：{url}")

        html = fetch_page(url)
        if html:
            movies = parse_html(html)
            all_movies.extend(movies)

        time.sleep(1)  # 防止被封

    return pd.DataFrame(all_movies)


# ========================
# 4️⃣ 可视化函数
# ========================
def visualize(df):
    plt.rcParams['font.sans-serif'] = ['SimHei']  # 解决中文乱码

    scores = df["评分"]

    plt.figure(figsize=(8, 5))

    # 直方图
    plt.hist(scores, bins=15, edgecolor="black")

    # 平均分线
    mean_score = np.mean(scores)
    plt.axvline(mean_score)

    plt.title("豆瓣 Top250 电影评分分布")
    plt.xlabel("评分")
    plt.ylabel("数量")

    print(f"平均评分：{mean_score:.2f}")

    plt.show()


# ========================
# 5️⃣ 主程序
# ========================
def main():
    df = crawl_douban()

    print("\n前5条数据：")
    print(df.head())

    # 保存数据
    df.to_csv("douban_top250.csv", index=False, encoding="utf-8-sig")
    print("\n数据已保存为 douban_top250.csv")

    # 可视化
    visualize(df)


if __name__ == "__main__":
    main()