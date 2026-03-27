import urllib.request
import json
import time

def get_urls(query, count=1):
    req = urllib.request.Request(f'https://unsplash.com/napi/search/photos?query={query}&per_page={count}', headers={'User-Agent': 'Mozilla/5.0'})
    res = json.loads(urllib.request.urlopen(req).read())['results']
    urls = [p['urls']['small'].split('?')[0] for p in res]
    return urls

print("Recent:")
print(get_urls("landscape+lake", 1))
print(get_urls("concert", 1))
print(get_urls("eiffel+tower", 1))
print(get_urls("horseshoe+bend", 1))
print(get_urls("businessman", 1))
