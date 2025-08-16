from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import similar

def safe_find_elements(parent, by, value, timeout=5):
    """安全查找元素，如果找不到返回空列表"""
    try:
        WebDriverWait(parent, timeout).until(
            EC.presence_of_element_located((by, value))
        )
        return parent.find_elements(by, value)
    except:
        return []

def crawl_word(driver, word):
    """爬取单个单词的信息"""
    print(f"\n{'='*50}")
    print(f"开始爬取单词: {word}")
    print(f"{'='*50}")
    
    driver.get(f"https://dict.youdao.com/result?word={word}&lang=en")
    
    print("\n-----------------爬取原始页面-----------------")

    # 词性和释义
    print("-----------词性和释义-------------")
    result_part_of_speech = ""
    result_meaning0 = ""
    pos_and_definition = safe_find_elements(driver, By.CLASS_NAME, "word-exp")
    if pos_and_definition:
        pad_counter1 = 1
        pad_counter2 = 1
        for element in pos_and_definition:
            try:
                part_of_speech = element.find_element(By.CLASS_NAME, "pos")
                print(f"第{pad_counter1}个词性是：{part_of_speech.text}")
                result_part_of_speech += part_of_speech.text + "/"
                pad_counter1 += 1
            except:
                pass
            try:
                definition = element.find_element(By.CLASS_NAME, "trans")
                print(f"第{pad_counter2}个词性的中文释义是：{definition.text}")
                result_meaning0 += definition.text + "/"
                pad_counter2 += 1
            except:
                pass
    else:
        print("未找到词性和释义内容")

    # 词组和释义
    print("\n-----------词组和释义-------------")
    result_phrase = []
    result_meaning1 = []
    phrase_and_meaning = safe_find_elements(driver, By.CLASS_NAME, "col2")
    if phrase_and_meaning:
        pam_counter1 = 1
        pam_counter2 = 1
        for element in phrase_and_meaning:
            try:
                phrase = element.find_element(By.CLASS_NAME, "point")
                print(f"第{pam_counter1}个词组是：{phrase.text}")
                result_phrase.append(phrase.text)
                pam_counter1 += 1
            except:
                pass
            try:
                meaning = element.find_element(By.CLASS_NAME, "sen-phrase")
                print(f"第{pam_counter2}个词组的中文释义是：{meaning.text}")
                result_meaning1.append(meaning.text)
                pam_counter2 += 1
            except:
                pass
    else:
        print("未找到词组和释义内容")

    # 例句和释义
    print("\n-----------例句和释义-------------")
    result_sentence = []
    result_meaning2 = []
    sentence_and_meaning = safe_find_elements(driver, By.CLASS_NAME, "col2")
    if sentence_and_meaning:
        sam_counter1 = 1
        sam_counter2 = 1
        for element in sentence_and_meaning:
            try:
                sentence = element.find_element(By.CLASS_NAME, "sen-eng")
                print(f"第{sam_counter1}个例句是：{sentence.text}")
                result_sentence.append(sentence.text)
                sam_counter1 += 1
            except:
                pass
            try:
                meaning = element.find_element(By.CLASS_NAME, "sen-ch")
                print(f"第{sam_counter2}个例句的中文释义是：{meaning.text}")
                result_meaning2.append(meaning.text)
                sam_counter2 += 1
            except:
                pass
    else:
        print("未找到例句和释义内容")

    # 词形变化
    print("\n-----------词形变化-------------")
    plural = None
    third_person = None
    present_participle = None
    past_tense = None
    past_participle = None
    comparative = None
    superlative = None
    form_and_status = safe_find_elements(driver, By.CLASS_NAME, "word-wfs-cell-less")
    if form_and_status:
        fas_counter1 = 1
        fas_counter2 = 1
        for element in form_and_status:
            try:
                status = element.find_element(By.CLASS_NAME, "transformation")
                print(f"第{fas_counter1}个词形变化是：{status.text}")
                fas_counter1 += 1
            except:
                pass
            try:
                form = element.find_element(By.CLASS_NAME, "wfs-name")
                print(f"第{fas_counter2}个词形变化的状态是：{form.text}")
                if form.text == "复数":
                    plural = status.text
                elif form.text == "第三人称单数":
                    third_person = status.text
                elif form.text == "现在分词":
                    present_participle = status.text
                elif form.text == "过去式":
                    past_tense = status.text
                elif form.text == "过去分词":
                    past_participle = status.text
                elif form.text == "比较级":
                    comparative = status.text
                elif form.text == "最高级":
                    superlative = status.text
                fas_counter2 += 1
            except:
                pass
    else:
        print("未找到词形变化内容")

    # 英英释义
    print("\n-----------------跳转到英英释义-----------------")
    result_source_definition = ""
    try:
        english_tabs = safe_find_elements(driver, By.CSS_SELECTOR, "li.tab-item[data-index='2']")
        if english_tabs:
            english_tab = english_tabs[0]
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", english_tab)
            time.sleep(1)
            driver.execute_script("arguments[0].click();", english_tab)
            
            if safe_find_elements(driver, By.CSS_SELECTOR, ".mcols-layout.per-tran"):
                print("-----------英英释义-------------")
                source_definition = driver.find_elements(By.CSS_SELECTOR, "li.mcols-layout.per-tran > div.col2")
                if source_definition:
                    for i, element in enumerate(source_definition, 1):
                        try:
                            source = element.find_element(By.TAG_NAME, "p")
                            print(f"第{i}个英英释义是：{source.text}")
                            result_source_definition += source.text + "/"
                        except:
                            pass
                else:
                    print("未找到英英释义内容")
            else:
                print("该单词没有英英释义")
        else:
            print("未找到英英释义标签")
    except Exception as e:
        print(f"切换英英释义标签失败: {e}")

    # 同近义词
    print("\n-----------------跳转到同近义词-----------------")
    result_synonyms = []
    try:
        usage_navs = safe_find_elements(driver, By.CSS_SELECTOR, "a[data-href='usage']")
        if usage_navs:
            usage_nav = usage_navs[0]
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", usage_nav)
            time.sleep(1)
            driver.execute_script("arguments[0].click();", usage_nav)
            
            if safe_find_elements(driver, By.ID, "catalogue_usage"):
                synonym_tabs = safe_find_elements(driver, By.CSS_SELECTOR, "#catalogue_usage .dict-tabs .tabs li.tab-item[data-index='1']")
                if synonym_tabs:
                    synonym_tab = synonym_tabs[0]
                    driver.execute_script("arguments[0].click();", synonym_tab)
                    
                    if safe_find_elements(driver, By.CSS_SELECTOR, ".syno-item"):
                        print("-----------同近义词-------------")
                        synonyms = driver.find_elements(By.CSS_SELECTOR, ".syno-item")
                        if synonyms:
                            for i, element in enumerate(synonyms, 1):
                                try:
                                    pos = element.find_element(By.CLASS_NAME, "index").text
                                    meaning = element.find_element(By.CLASS_NAME, "synptran").text
                                    words = element.find_element(By.CLASS_NAME, "clickable").text
                                    print(f"{i}. {pos} {meaning}: {words}")
                                    result_synonyms.append(words)
                                except Exception as e:
                                    print(f"获取同近义词时出错: {e}")
                        else:
                            print("未找到同近义词内容")
                    else:
                        print("该单词没有同近义词")
                else:
                    print("未找到同近义词标签")
            else:
                print("未找到用法内容区")
        else:
            print("未找到用法导航标签")
    except Exception as e:
        print(f"切换到同近义词标签失败: {e}")

    # 同根词
    print("\n-----------------跳转到同根词-----------------")
    result_rootForms = []
    try:
        usage_navs = safe_find_elements(driver, By.CSS_SELECTOR, "a[data-href='usage']")
        if usage_navs:
            usage_nav = usage_navs[0]
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", usage_nav)
            time.sleep(1)
            driver.execute_script("arguments[0].click();", usage_nav)
            
            if safe_find_elements(driver, By.ID, "catalogue_usage"):
                rootword_tabs = safe_find_elements(driver, By.CSS_SELECTOR, "#catalogue_usage .dict-tabs .tabs li.tab-item[data-index='2']")
                if rootword_tabs:
                    rootword_tab = rootword_tabs[0]
                    driver.execute_script("arguments[0].click();", rootword_tab)
                    
                    if safe_find_elements(driver, By.CSS_SELECTOR, ".rel_word"):
                        print("-----------同根词-------------")
                        # 获取词根
                        root_words = safe_find_elements(driver, By.CSS_SELECTOR, ".rel_word .trans-container > p")
                        if root_words:
                            print(f"词根: {root_words[0].text}")
                        
                        # 获取各个词性的同根词
                        word_items = safe_find_elements(driver, By.CSS_SELECTOR, ".rel_word_item")
                        if word_items:
                            for item in word_items:
                                try:
                                    # 获取词性
                                    pos = item.find_element(By.CLASS_NAME, "pos").text
                                    print(f"\n{pos}:")
                                    
                                    # 获取该词性下的所有同根词
                                    rel_contents = item.find_elements(By.CSS_SELECTOR, ".rel_content p")
                                    for content in rel_contents:
                                        try:
                                            word = content.find_element(By.CLASS_NAME, "point").text
                                            meaning = content.text.replace(word, "").strip()
                                            print(f"  {word}: {meaning}")
                                            result_rootForms.append(word)
                                        except:
                                            pass
                                except Exception as e:
                                    print(f"获取同根词时出错: {e}")
                        else:
                            print("未找到同根词内容")
                    else:
                        print("该单词没有同根词")
                else:
                    print("未找到同根词标签")
            else:
                print("未找到用法内容区")
        else:
            print("未找到用法导航标签")
    except Exception as e:
        print(f"切换到同根词标签失败: {e}")

    result_similarForms = similar.get_similar_words(word)

    return result_part_of_speech, result_meaning0, result_phrase, result_meaning1, result_sentence, result_meaning2, \
        plural, third_person, present_participle, past_tense, past_participle, comparative, superlative, result_synonyms, \
        result_rootForms, result_similarForms, result_source_definition

def main():
    # 初始化浏览器
    s = Service("chrome/chromedriver-win64/chromedriver.exe")
    chrome_options = Options()
    chrome_options.binary_location = "chrome/chrome-win64/chrome.exe"
    driver = webdriver.Chrome(service=s, options=chrome_options)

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
                result_part_of_speech, result_meaning0, result_phrase, result_meaning1, result_sentence, result_meaning2, plural, third_person, present_participle, past_tense, past_participle, comparative, superlative, result_synonyms, result_rootForms, result_similarForms, result_source_definition = crawl_word(driver, word)
                time.sleep(2)  # 每个单词之间间隔2秒
            except Exception as e:
                print(f"爬取单词 {word} 时出错: {e}")
                continue
        print(result_part_of_speech)
        print(result_meaning0)
        print(result_phrase)
        print(result_meaning1)
        print(result_sentence)
        print(result_meaning2)
        print(plural)
        print(third_person)
        print(present_participle)
        print(past_tense)
        print(past_participle)
        print(comparative)
        print(superlative)
        print(result_synonyms)
        print(result_rootForms)
        print(result_similarForms)
        print(result_source_definition)
                
    finally:
        driver.close()

if __name__ == "__main__":
    main()