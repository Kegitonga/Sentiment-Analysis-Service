"""sentiment.py - rules based sentiment demo
Replace with transformer model for better accuracy.
"""
def sentiment(text):
    t = text.lower()
    pos = any(w in t for w in ['good','great','love','excellent','happy'])
    neg = any(w in t for w in ['bad','terrible','hate','angry','sad'])
    if pos and not neg:
        return 'positive'
    if neg and not pos:
        return 'negative'
    return 'neutral'

if __name__ == '__main__':
    print(sentiment('I love this product'))
