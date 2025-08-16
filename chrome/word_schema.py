class Example:
    def __init__(self, sentence, meaning):
        self.sentence = sentence
        self.meaning = meaning
    
    def to_dict(self):
        return {
            'sentence': self.sentence,
            'meaning': self.meaning
        }

class Phrase:
    def __init__(self, phrase, meaning):
        self.phrase = phrase
        self.meaning = meaning
    
    def to_dict(self):
        return {
            'phrase': self.phrase,
            'meaning': self.meaning
        }

class Form:
    def __init__(self, plural, third_person, present_participle, past_tense, past_participle, comparative, superlative):
        self.plural = plural
        self.third_person = third_person
        self.present_participle = present_participle
        self.past_tense = past_tense
        self.past_participle = past_participle
        self.comparative = comparative
        self.superlative = superlative
    
    def to_dict(self):
        return {
            'plural': self.plural,
            'third_person': self.third_person,
            'present_participle': self.present_participle,
            'past_tense': self.past_tense,
            'past_participle': self.past_participle,
            'comparative': self.comparative,
            'superlative': self.superlative
        }

class WordSchema:
    def __init__(self, word, part_of_speech, definition, source_definition, examples, phrases, forms, similar_forms, 
    root_forms, synonyms, antonyms, source_lang='en', target_lang='zh'):
        self.word = word
        self.part_of_speech = part_of_speech
        self.definition = definition
        self.source_definition = source_definition
        self.examples = examples
        self.phrases = phrases
        self.forms = forms
        self.similar_forms = similar_forms
        self.root_forms = root_forms
        self.synonyms = synonyms
        self.antonyms = antonyms
        self.source_lang = source_lang
        self.target_lang = target_lang
    
    def to_dict(self):
        return {
            'word': self.word,
            'part_of_speech': self.part_of_speech,
            'definition': self.definition,
            'source_definition': self.source_definition,
            'examples': [e.to_dict() for e in self.examples] if self.examples else [],
            'phrases': [p.to_dict() for p in self.phrases] if self.phrases else [],
            'forms': self.forms.to_dict() if self.forms else None,
            'similar_forms': self.similar_forms,
            'root_forms': self.root_forms,
            'synonyms': self.synonyms,
            'antonyms': self.antonyms,
            'source_lang': self.source_lang,
            'target_lang': self.target_lang
        }