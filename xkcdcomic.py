import requests,os,time
from bs4 import BeautifulSoup
url="https://xkcd.com/"
os.makedirs("xkcd",exist_ok=True)
num_downloads=0
max_downloads=10
while not url.endswith("#") and num_downloads<max_downloads:
    print(f"Downloading page {url}...")
    res=requests.get(url)
    res.raise_for_status()
    soup= BeautifulSoup(res.text,"lxml")
    comic_elem=soup.select("#comic img")
    if comic_elem==[]:
        print("couldn't find comic image")
    else:
        comic_url='https:' + comic_elem[0].get('src')
        print(f"https:" + comic_elem[0].get('src'))
        res_=requests.get(comic_url)
        res_.raise_for_status()


        #saving img
        with open(os.path.join("xkcd",os.path.basename(comic_url)),"wb") as image_file:

            for chunk in res_.iter_content(100000):
                image_file.write(chunk)

        #prev button link
        prev_link=soup.select('a[rel="prev"]')[0]
        url= 'https://xkcd.com'+prev_link.get("href")
        num_downloads+=1
        time.sleep(1)
print("Done")
