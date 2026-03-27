import urllib.request
import json

def get_urls(query):
    req = urllib.request.Request(f'https://unsplash.com/napi/search/photos?query={query}', headers={'User-Agent': 'Mozilla'})
    res = json.loads(urllib.request.urlopen(req).read())['results']
    for p in res[:3]:
        print(query + ": " + p['urls']['raw'])

get_urls("shinkansen")
get_urls("shibuya_fog")
get_urls("tokyo_fireworks")
