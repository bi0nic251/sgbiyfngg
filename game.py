    import requests

    url = "https://www.example.com"
    response = requests.get(url)
    if response.status_code == 200:
        html_content = response.text
        with open("downloaded_page.html", "w", encoding="utf-8") as f:
            f.write(html_content)
        print("HTML content saved to downloaded_page.html")
    else:
        print(f"Failed to retrieve page. Status code: {response.status_code}")
