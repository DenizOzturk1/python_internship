import urllib.request

url1="https://www.google.com/url?sa=i&url=https%3A%2F%2Figate-eg.com%2Fwhat-is-python%2F&psig=AOvVaw1hBOogwPh2y94QCBngenBj&ust=1755175964390000&source=images&cd=vfe&opi=89978449&ved=0CBUQjRxqFwoTCKCAlZfqh48DFQAAAAAdAAAAABAX"
url2="https://cdn.britannica.com/28/239528-050-D89C8118/reticulated-python-Malayopython-reticulatus.jpg"
url3="https://www.google.com/url?sa=i&url=https%3A%2F%2Fwww.udemy.com%2Fcourse%2Fpython-django-the-practical-guide%2F%3Fsrsltid%3DAfmBOooQBSPeTgDUzGR-WvktUKNNgGZl4IrdEVJfSIK0HwJhf0l-xRh-&psig=AOvVaw2haRleRg2AtpsG4HrlbTI1&ust=1755176112209000&source=images&cd=vfe&opi=89978449&ved=0CBUQjRxqFwoTCKji6Nbqh48DFQAAAAAdAAAAABAM"


url_listesi=[url1,url2,url3]
say=1
for i in url_listesi:
    urllib.request.urlretrieve(i,"resim"+str(say)+".jpg")
    say+=1