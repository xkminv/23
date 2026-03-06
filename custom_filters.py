from django import template

register = template.Library()

bad_words = ['редиска']

@register.filter(name='censor')
def censor(value):
    if not isinstance(value, str):
        raise TypeError('Фильтр censor применяется только к строкам')

    text = value

    for word in bad_words:
        censor_word = word[0] + '*' * (len(word) - 1)
        text = text.replace(word, censor_word)
        text = text.replace(word.capitalize(), censor_word)

    return text
