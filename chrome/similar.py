import nltk
from nltk.metrics import edit_distance
from nltk.corpus import words

# 首次运行需下载NLTK词库（仅第一次需要）
# nltk.download('words')

def get_similar_words(input_word, max_distance=4, num_results=10):
    """
    获取输入单词的形近词（基于拼写相似度）
    
    参数:
        input_word (str): 要查询的英文单词
        max_distance (int): 最大允许的编辑距离（默认2）
        num_results (int): 返回的相似词数量（默认10）
        
    返回:
        list: 形近词列表，按编辑距离排序
    """
    # 确保输入是纯字母且小写
    input_word = input_word.lower().strip()
    if not input_word.isalpha():
        return []
    
    # 加载NLTK的英文词库（离线）
    word_list = [w.lower() for w in words.words() if w.isalpha()]
    
    # 计算编辑距离并筛选
    similar_words = []
    for word in word_list:
        # 跳过自身且长度相差不超过max_distance的单词
        if word == input_word:
            continue
        if abs(len(word) - len(input_word)) > max_distance:
            continue
            
        distance = edit_distance(input_word, word)
        if distance <= max_distance:
            similar_words.append((word, distance))
    
    # 按编辑距离排序
    similar_words.sort(key=lambda x: x[1])
    
    # 返回前num_results个单词（去掉距离值）
    return [word for word, dist in similar_words[:num_results]]

# 示例用法
if __name__ == "__main__":
    test_word = "congratulation"
    similar = get_similar_words(test_word)
    print(f"与 '{test_word}' 拼写相似的词: {similar}")