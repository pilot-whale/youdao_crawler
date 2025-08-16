from word_schema import WordSchema
from word_schema import Example
from word_schema import Phrase
from word_schema import Form
import json
import crawler
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def main():
    # 初始化浏览器
    s = Service("chrome/chromedriver-win64/chromedriver.exe")
    chrome_options = Options()
    chrome_options.binary_location = "chrome/chrome-win64/chrome.exe"
    driver = webdriver.Chrome(service=s, options=chrome_options)

    all_words = []

    try:
        # 读取单词列表
        with open("chrome/word_list.txt", "r", encoding="utf-8") as f:
            words = [line.strip() for line in f if line.strip()]
        
        if not words:
            print("word_list.txt中没有找到单词！")
            return
        
        print(f"找到 {len(words)} 个需要爬取的单词")
        
        # 依次爬取每个单词
        for word in words:
            try:
                result_part_of_speech, result_meaning0, result_phrase, result_meaning1, result_sentence, result_meaning2, plural, third_person, present_participle, past_tense, past_participle, comparative, superlative, result_synonyms, result_rootForms, result_similarForms, result_source_definition = crawler.crawl_word(driver, word)

                # 组装例句，词组，词形变化
                examples = []
                phrases = []
                for example in zip(result_sentence, result_meaning2):
                    examples.append(Example(example[0], example[1]))
                for phrase in zip(result_phrase, result_meaning1):
                    phrases.append(Phrase(phrase[0], phrase[1]))

                forms = Form(plural, third_person, present_participle, past_tense, past_participle, comparative, superlative)

                # 组装单词模式
                word_schema = WordSchema(
                    word=word, 
                    part_of_speech=result_part_of_speech, 
                    definition=result_meaning0, 
                    source_definition=result_source_definition, 
                    examples=examples, 
                    phrases=phrases, 
                    forms=forms, 
                    similar_forms=result_similarForms,
                    root_forms=result_rootForms, 
                    synonyms=result_synonyms,
                    antonyms=None)

                # 转换为字典
                word_dict = word_schema.to_dict()
                # 暂存
                all_words.append(word_dict)

                time.sleep(2)  # 每个单词之间间隔2秒
            except Exception as e:
                print(f"爬取单词 {word} 时出错: {e}")
                continue
                
    finally:
        driver.close()

    # 所有单词处理完成后，一次性写入JSON文件
    with open("result/words.json", "w", encoding="utf-8") as f:
        json.dump(all_words, f, ensure_ascii=False, indent=4)

if __name__ == "__main__":
    main()