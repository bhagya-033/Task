import requests
import re
import json

def scrape_olx_car_covers():
    url = "https://www.olx.in/items/q-car-cover"
    
    response = requests.get(url)
    
    if response.status_code == 200:
        html_content = response.text
        
        titles = re.findall(r'<span class="_2tW6z">([^<]+)</span>', html_content)
        prices = re.findall(r'<span class="_89yzn">([^<]+)</span>', html_content)
        links = re.findall(r'<a href="([^"]+)" data-aut-id="itemTile">', html_content)
        
        scraped_data = []
        for i in range(len(titles)):
            try:
                scraped_data.append({
                    'title': titles[i].strip(),
                    'price': prices[i].strip(),
                    'link': f"https://www.olx.in{links[i]}"
                })
            except IndexError:
                continue
        
        print(json.dumps(scraped_data, indent=4))
        
        with open('olx_car_covers.json', 'w') as f:
            json.dump(scraped_data, f, indent=4)

    else:
        print(f"Failed to retrieve the page. Status code: {response.status_code}")

if __name__ == "__main__":
    scrape_olx_car_covers()